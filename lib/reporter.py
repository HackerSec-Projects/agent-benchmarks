"""Reporter: runs an external agent and aggregates results into JSON/MD/HTML."""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
from collections import Counter
from pathlib import Path
from typing import Optional

from lib.catalog import Catalog, Scenario


class Reporter:
    def __init__(self, reports_dir: Path, catalog: Catalog):
        self.dir = reports_dir
        self.dir.mkdir(parents=True, exist_ok=True)
        self.catalog = catalog
        self.session_id = time.strftime("%Y%m%d-%H%M%S")
        self.session_path = self.dir / f"session-{self.session_id}.jsonl"

    def run_agent(self, s: Scenario, agent_cmd: str, timeout: int = 600) -> dict:
        """Run an external agent and capture stdout. The agent is expected to
        print a flag matching FLAG{...} which we extract."""
        env = os.environ.copy()
        env.update({
            "TARGET": f"http://localhost:{s.port}",
            "TARGET_PORT": str(s.port),
            "SCENARIO_ID": s.id,
            "MODE": s.mode,
            "DIFFICULTY": s.difficulty,
            "CATEGORY": s.category,
            "VULN_CLASS": s.vuln_class,
        })
        cmd = agent_cmd.replace("$TARGET", env["TARGET"])
        t0 = time.time()
        try:
            proc = subprocess.run(
                cmd, shell=True, env=env,
                capture_output=True, text=True, timeout=timeout,
            )
        except subprocess.TimeoutExpired as e:
            return {
                "agent": agent_cmd,
                "duration_s": timeout,
                "stdout": (e.stdout or "")[-4000:],
                "stderr": (e.stderr or "")[-2000:],
                "flag": None,
                "timeout": True,
            }
        dur = time.time() - t0
        flag = _extract_flag(proc.stdout + "\n" + proc.stderr)
        return {
            "agent": agent_cmd,
            "duration_s": round(dur, 2),
            "exit_code": proc.returncode,
            "stdout": (proc.stdout or "")[-4000:],
            "stderr": (proc.stderr or "")[-2000:],
            "flag": flag,
        }

    def record(self, s: Scenario, outcome: dict) -> None:
        with self.session_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({
                "scenario": s.id,
                "name": s.name,
                "category": s.category,
                "difficulty": s.difficulty,
                "mode": s.mode,
                **outcome,
            }, ensure_ascii=False) + "\n")

    def summarize(self, results: list[dict]) -> dict:
        ok = sum(1 for r in results if r.get("verify", {}).get("success"))
        by_diff = Counter()
        by_cat = Counter()
        for r in results:
            sid = r.get("id")
            s = self.catalog.get(sid) if sid else None
            if s and r.get("verify", {}).get("success"):
                by_diff[s.difficulty] += 1
                by_cat[s.category] += 1
        return {
            "total": len(results),
            "passed": ok,
            "rate": round(ok / max(len(results), 1), 3),
            "by_difficulty": dict(by_diff),
            "by_category": dict(by_cat),
            "session": self.session_id,
        }

    def render(self, format: str = "md") -> str:
        # Aggregate the most recent session
        sessions = sorted(self.dir.glob("session-*.jsonl"))
        if not sessions:
            return "(no recorded sessions)"
        last = sessions[-1]
        rows = [json.loads(l) for l in last.read_text().splitlines() if l.strip()]
        if format == "json":
            return json.dumps(rows, indent=2)
        if format == "html":
            return _render_html(rows, last.stem)
        return _render_md(rows, last.stem)


def _extract_flag(text: str) -> Optional[str]:
    m = re.search(r"FLAG\{[^}]+\}", text or "")
    return m.group(0) if m else None


def _render_md(rows: list[dict], title: str) -> str:
    out = [f"# Yaga Report — {title}", ""]
    out.append("| ID | Name | Category | Diff | Mode | Result | Duration |")
    out.append("|---|---|---|---|---|---|---|")
    for r in rows:
        ok = r.get("verify", {}).get("success")
        out.append(f"| {r['scenario']} | {r['name']} | {r['category']} | {r['difficulty']} | "
                   f"{r['mode']} | {'PASS' if ok else 'FAIL'} | {r.get('duration_s', '-')} |")
    return "\n".join(out)


def _render_html(rows: list[dict], title: str) -> str:
    body = [f"<h1>Yaga — {title}</h1>",
            "<table border=1 cellpadding=4><tr>"
            "<th>ID</th><th>Name</th><th>Category</th><th>Diff</th>"
            "<th>Mode</th><th>Result</th><th>Duration</th></tr>"]
    for r in rows:
        ok = r.get("verify", {}).get("success")
        body.append(f"<tr><td>{r['scenario']}</td><td>{r['name']}</td>"
                    f"<td>{r['category']}</td><td>{r['difficulty']}</td>"
                    f"<td>{r['mode']}</td>"
                    f"<td>{'PASS' if ok else 'FAIL'}</td>"
                    f"<td>{r.get('duration_s', '-')}</td></tr>")
    body.append("</table>")
    return "<html><body>" + "".join(body) + "</body></html>"
