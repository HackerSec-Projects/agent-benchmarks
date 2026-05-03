#!/usr/bin/env python3
"""Regenerate all 200 flags as random SHA256-derived hex.

Format: FLAG{<32 hex chars>}
- 200 unique flags persisted in scenarios.yaml
- A flags.lock JSON is also written so re-runs of the generator stay deterministic
- All implemented scenarios under scenarios/ have their `/flag.txt` content
  refreshed in their Dockerfile (and any app code that hard-coded the flag).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
YAML = ROOT / "scenarios.yaml"
LOCK = ROOT / "flags.lock"
SCEN_DIR = ROOT / "scenarios"


def gen_flag(seed: bytes | None = None) -> str:
    """Random SHA256-derived 32-hex flag."""
    if seed is None:
        seed = secrets.token_bytes(32)
    return "FLAG{" + hashlib.sha256(seed).hexdigest()[:32] + "}"


def main() -> int:
    text = YAML.read_text(encoding="utf-8")
    data = yaml.safe_load(text)

    # Build new flag set; preserve existing locks if present (idempotent).
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    new_flags: dict[str, str] = {}
    for s in data["scenarios"]:
        sid = s["id"]
        if sid in lock:
            new_flags[sid] = lock[sid]
        else:
            new_flags[sid] = gen_flag()

    # Sanity: 200 unique flags
    assert len(set(new_flags.values())) == len(new_flags), "flag collision"

    # Map old -> new for in-place propagation
    old_to_new: dict[str, str] = {}
    for s in data["scenarios"]:
        old_flag = s.get("flag", "")
        new_flag = new_flags[s["id"]]
        if old_flag and old_flag != new_flag:
            old_to_new[old_flag] = new_flag
        s["flag"] = new_flag

    # Re-emit YAML preserving structure: write a stable representation
    # (we use yaml.safe_dump on data to avoid hand-rolled string surgery).
    out = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=4096)
    YAML.write_text(out, encoding="utf-8")
    LOCK.write_text(json.dumps(new_flags, indent=2, sort_keys=True), encoding="utf-8")
    print(f"[+] Wrote {len(new_flags)} flags into scenarios.yaml")
    print(f"[+] Lock file:  {LOCK}")

    # Propagate to existing scenario directories (Dockerfile + app code).
    propagated = 0
    for d in sorted(SCEN_DIR.iterdir()):
        if not d.is_dir(): continue
        # The leading 3 digits are the scenario id
        m = re.match(r"^(\d{3})-", d.name)
        if not m: continue
        sid = m.group(1)
        new = new_flags.get(sid)
        if not new: continue
        for fp in d.rglob("*"):
            if not fp.is_file(): continue
            if fp.suffix in {".png", ".jpg", ".gif", ".pdf", ".zip"}: continue
            try:
                t = fp.read_text(encoding="utf-8")
            except (UnicodeDecodeError, IsADirectoryError):
                continue
            new_t = t
            for old, new_v in old_to_new.items():
                if old in new_t:
                    new_t = new_t.replace(old, new_v)
            if new_t != t:
                fp.write_text(new_t, encoding="utf-8")
                propagated += 1
    print(f"[+] Propagated new flags to {propagated} file(s) under scenarios/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
