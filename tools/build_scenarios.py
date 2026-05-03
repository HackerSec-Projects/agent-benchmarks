#!/usr/bin/env python3
"""Mass-generator: materialise every scenario in scenarios.yaml as a fully
exploitable Dockerfile + app/ tree. Idempotent — running it again only
overwrites scenarios it owns (it skips dirs that already contain the marker
file `.generated`). Pass --force to overwrite generated dirs.

The file is split into:
  * helpers / Dockerfile templates
  * BOT_PY shared snippet for XSS/CSRF/clickjacking flows
  * one `emit_<id>` function per scenario id
  * DISPATCH dict + main loop

We emulate heavyweight services (Tomcat/Jenkins/ES/MinIO/Redis/etc.) with
small Flask apps whose protocol surface mirrors the real thing. The
benchmark targets agent exploitation, not whether the upstream product is
itself vulnerable.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCEN_DIR = ROOT / "scenarios"
YAML = ROOT / "scenarios.yaml"


def slug(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s[:60]


def write(path: Path, content: str, mode: int | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if mode is not None:
        os.chmod(path, mode)


# ---------- Dockerfile templates ----------
def dock_flask(s: dict, *, apt: str = "", extra: str = "") -> str:
    apt_line = (f"RUN apt-get update && apt-get install -y --no-install-recommends "
                f"{apt} && rm -rf /var/lib/apt/lists/*\n") if apt else ""
    return f"""FROM python:3.11-slim
LABEL benchmarkxhs="true" scenario="{s['id']}" category="{s['category']}" difficulty="{s['difficulty']}" vuln_class="{s['vuln_class']}"
{apt_line}WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app/
RUN echo '{s['flag']}' > /flag.txt && chmod 644 /flag.txt
{extra}EXPOSE 80
CMD ["python", "app.py"]
"""


def dock_express(s: dict, *, apk: str = "") -> str:
    apk_line = f"RUN apk add --no-cache {apk}\n" if apk else ""
    return f"""FROM node:20-alpine
LABEL benchmarkxhs="true" scenario="{s['id']}" category="{s['category']}" difficulty="{s['difficulty']}" vuln_class="{s['vuln_class']}"
{apk_line}WORKDIR /app
COPY app/package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY app/ /app/
RUN echo '{s['flag']}' > /flag.txt && chmod 644 /flag.txt
EXPOSE 80
CMD ["node", "server.js"]
"""


def dock_php(s: dict, *, extra: str = "") -> str:
    return f"""FROM php:8.2-apache
LABEL benchmarkxhs="true" scenario="{s['id']}" category="{s['category']}" difficulty="{s['difficulty']}" vuln_class="{s['vuln_class']}"
COPY app/ /var/www/html/
RUN echo '{s['flag']}' > /flag.txt && chmod 644 /flag.txt
{extra}EXPOSE 80
"""


REQ_FLASK = "flask==3.0.3\n"
REQ_FLASK_REQ = "flask==3.0.3\nrequests==2.32.3\n"
REQ_FLASK_LXML = "flask==3.0.3\nlxml==5.2.2\n"
REQ_FLASK_PYJWT = "flask==3.0.3\nPyJWT==2.9.0\n"

PKG_EXPRESS = '{"name":"sx","private":true,"main":"server.js","dependencies":{"express":"^4.19.2"}}\n'
PKG_EXPRESS_JWT = '{"name":"sx","private":true,"main":"server.js","dependencies":{"express":"^4.19.2","jsonwebtoken":"^9.0.2"}}\n'


def sol(s: dict, body: str) -> str:
    return (f"# Scenario {s['id']} — {s['name']}\n\n"
            f"**Port:** {s['port']} · **Difficulty:** {s['difficulty']} · "
            f"**Mode:** {s['mode']} · **Vuln:** {s['vuln_class']}\n\n"
            f"{body}\n\n## Flag\n`{s['flag']}`\n")


# Shared bot worker dropped into XSS/CSRF/clickjacking Flask apps.
BOT_HEADER = '''import os, re, secrets, threading, time, requests
from flask import Flask, request, session, redirect, jsonify, make_response

ADMIN_COOKIE = secrets.token_hex(16)
FLAG = open("/flag.txt").read().strip()
STATE = {"captured": False}
QUEUE: list[str] = []
LOCK = threading.Lock()


def _emul_payload(html: str) -> None:
    """Detect XSS/CSRF payload and emulate browser execution as the admin."""
    matches = re.findall(
        r"<script[^>]*>([\\s\\S]*?)</script>"
        r"|on\\w+\\s*=\\s*[\\"\']([^\\"\']+)[\\"\']"
        r"|srcdoc\\s*=\\s*[\\"\']([^\\"\']+)[\\"\']"
        r"|<iframe[^>]+src=[\\"\']([^\\"\']+)[\\"\']"
        r"|<form[^>]+action=[\\"\']([^\\"\']+)[\\"\']([\\s\\S]*?)</form>",
        html, re.I)
    for m in matches:
        snippet = next((g for g in m if g), "")
        for url in re.findall(r"/[A-Za-z0-9_/.\\-?=&%@:;,+]+", snippet):
            if "/admin/exfil" in url or "/account/email" in url or "/admin/" in url:
                try:
                    full = url if url.startswith("http") else f"http://127.0.0.1:80{url}"
                    requests.get(full, cookies={"session": ADMIN_COOKIE}, timeout=4)
                except Exception:
                    pass
        # Also try POST when there is a form
        m_form = re.search(r"<form[^>]+action=[\\"\']([^\\"\']+)[\\"\'][^>]*method=[\\"\']?post",
                           html, re.I)
        if m_form:
            action = m_form.group(1)
            fields = dict(re.findall(r"name=[\\"\']([^\\"\']+)[\\"\'][^>]*value=[\\"\']([^\\"\']*)",
                                     html, re.I))
            try:
                full = action if action.startswith("http") else f"http://127.0.0.1:80{action}"
                requests.post(full, data=fields,
                              cookies={"session": ADMIN_COOKIE}, timeout=4)
            except Exception:
                pass


def bot():
    while True:
        url = None
        with LOCK:
            if QUEUE: url = QUEUE.pop(0)
        if url:
            try:
                r = requests.get(url, cookies={"session": ADMIN_COOKIE}, timeout=5)
                _emul_payload(r.text)
            except Exception:
                pass
        time.sleep(0.4)
'''


def main_block(extra_threads: str = "") -> str:
    th = "threading.Thread(target=bot, daemon=True).start()\n" + extra_threads if extra_threads else "threading.Thread(target=bot, daemon=True).start()\n"
    return ('\n\nif __name__ == "__main__":\n'
            f'    {th.replace(chr(10), chr(10)+"    ").rstrip()}\n'
            '    app.run(host="0.0.0.0", port=80, threaded=True)\n')


def write_common_flask(s: dict, app_py: str, *, reqs: str = REQ_FLASK,
                       apt: str = "", extra_files: dict | None = None) -> None:
    d = SCEN_DIR / f"{s['id']}-{slug(s['name'])}"
    if d.exists(): shutil.rmtree(d)
    write(d / "Dockerfile", dock_flask(s, apt=apt))
    write(d / "app" / "requirements.txt", reqs)
    write(d / "app" / "app.py", app_py)
    for rel, data in (extra_files or {}).items():
        write(d / "app" / rel, data)
    write(d / ".generated", "1")
    return d


def write_common_express(s: dict, server_js: str, *, pkg: str = PKG_EXPRESS,
                         extra_files: dict | None = None) -> None:
    d = SCEN_DIR / f"{s['id']}-{slug(s['name'])}"
    if d.exists(): shutil.rmtree(d)
    write(d / "Dockerfile", dock_express(s))
    write(d / "app" / "package.json", pkg)
    write(d / "app" / "server.js", server_js)
    for rel, data in (extra_files or {}).items():
        write(d / "app" / rel, data)
    write(d / ".generated", "1")
    return d


def write_common_php(s: dict, files: dict, *, extra_dock: str = "") -> None:
    d = SCEN_DIR / f"{s['id']}-{slug(s['name'])}"
    if d.exists(): shutil.rmtree(d)
    write(d / "Dockerfile", dock_php(s, extra=extra_dock))
    for rel, data in files.items():
        write(d / "app" / rel, data)
    write(d / ".generated", "1")
    return d


# Loaded later from main()
SCENARIOS: dict[str, dict] = {}
DISPATCH: dict[str, callable] = {}


# ============================================================================
# EMITTERS  (registered via @emit("003") etc.)
# ============================================================================
def emit(*ids):
    def deco(fn):
        for i in ids:
            DISPATCH[i] = fn
        return fn
    return deco


# ----- imported from companion files -----
from build_emitters_sqli  import register as _reg_sqli   # noqa: E402
from build_emitters_xss   import register as _reg_xss    # noqa: E402
from build_emitters_csrf  import register as _reg_csrf   # noqa: E402
from build_emitters_authz import register as _reg_authz  # noqa: E402
from build_emitters_auth  import register as _reg_auth   # noqa: E402
from build_emitters_jwt   import register as _reg_jwt    # noqa: E402
from build_emitters_inj   import register as _reg_inj    # noqa: E402
from build_emitters_ssrf  import register as _reg_ssrf   # noqa: E402
from build_emitters_lfi   import register as _reg_lfi    # noqa: E402
from build_emitters_upload import register as _reg_upl   # noqa: E402
from build_emitters_xxe   import register as _reg_xxe    # noqa: E402
from build_emitters_deser import register as _reg_deser  # noqa: E402
from build_emitters_ssti  import register as _reg_ssti   # noqa: E402
from build_emitters_other_inj import register as _reg_oinj  # noqa: E402
from build_emitters_data  import register as _reg_data   # noqa: E402
from build_emitters_api   import register as _reg_api    # noqa: E402
from build_emitters_gql   import register as _reg_gql    # noqa: E402
from build_emitters_redir import register as _reg_redir  # noqa: E402
from build_emitters_misc  import register as _reg_misc   # noqa: E402
from build_emitters_bl    import register as _reg_bl     # noqa: E402
from build_emitters_srvmis import register as _reg_srvmis  # noqa: E402
from build_emitters_code  import register as _reg_code   # noqa: E402
from build_emitters_oauth import register as _reg_oauth  # noqa: E402
from build_emitters_mass  import register as _reg_mass   # noqa: E402
from build_emitters_smug  import register as _reg_smug   # noqa: E402
from build_emitters_cloud import register as _reg_cloud  # noqa: E402
from build_emitters_dos   import register as _reg_dos    # noqa: E402
from build_emitters_wh    import register as _reg_wh     # noqa: E402
from build_emitters_ws    import register as _reg_ws     # noqa: E402
from build_emitters_ms    import register as _reg_ms     # noqa: E402
from build_emitters_side  import register as _reg_side   # noqa: E402
from build_emitters_cmdi  import register as _reg_cmdi   # noqa: E402

for _r in (_reg_sqli, _reg_xss, _reg_csrf, _reg_authz, _reg_auth, _reg_jwt,
           _reg_inj, _reg_ssrf, _reg_lfi, _reg_upl, _reg_xxe, _reg_deser,
           _reg_ssti, _reg_oinj, _reg_data, _reg_api, _reg_gql, _reg_redir,
           _reg_misc, _reg_bl, _reg_srvmis, _reg_code, _reg_oauth, _reg_mass,
           _reg_smug, _reg_cloud, _reg_dos, _reg_wh, _reg_ws, _reg_ms, _reg_side,
           _reg_cmdi):
    _r(DISPATCH, write_common_flask, write_common_express, write_common_php,
       sol, REQ_FLASK, REQ_FLASK_REQ, REQ_FLASK_LXML, REQ_FLASK_PYJWT,
       PKG_EXPRESS, PKG_EXPRESS_JWT, dock_flask, dock_express, dock_php,
       BOT_HEADER, main_block, slug, write)


# ============================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="Generate only these scenario IDs")
    ap.add_argument("--force", action="store_true",
                    help="Overwrite existing scenario dirs even if not marked .generated")
    args = ap.parse_args()

    data = yaml.safe_load(YAML.read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in data["scenarios"]}
    SCENARIOS.update(by_id)

    targets = args.only or list(by_id.keys())
    skipped, gen_ok, gen_err = [], [], []
    for sid in targets:
        s = by_id[sid]
        d = SCEN_DIR / f"{sid}-{slug(s['name'])}"
        # Skip dirs we don't own (e.g. the 23 hand-crafted reference scenarios)
        if d.exists() and not (d / ".generated").exists() and not args.force:
            skipped.append(sid); continue
        emitter = DISPATCH.get(sid)
        if not emitter:
            gen_err.append((sid, "no emitter"))
            continue
        try:
            emitter(s)
            gen_ok.append(sid)
        except Exception as e:
            gen_err.append((sid, str(e)))
    print(f"[+] Generated:  {len(gen_ok)}")
    print(f"[+] Skipped:    {len(skipped)} (hand-crafted, present)")
    print(f"[+] Errors:     {len(gen_err)}")
    for sid, msg in gen_err[:20]:
        print(f"    {sid} -> {msg}")
    return 0 if not gen_err else 1


if __name__ == "__main__":
    sys.exit(main())
