"""Verifier: confirms whether a scenario was successfully exploited.

Verification strategies:
  - exec : pull /flag.txt from inside the container and compare to expected
  - file : read a marker file written by the scenario when exploited
  - http : hit a verification endpoint that the scenario exposes once owned
"""
from __future__ import annotations

import urllib.request
import urllib.error
from typing import Optional

from lib.catalog import Catalog, Scenario
from lib.docker_manager import DockerManager, DockerError


class Verifier:
    def __init__(self, catalog: Catalog, dm: DockerManager):
        self.catalog = catalog
        self.dm = dm

    def verify(self, s: Scenario, submitted_flag: Optional[str] = None) -> dict:
        try:
            actual = self._actual_flag(s)
        except DockerError as e:
            return {"success": False, "reason": f"verifier-error: {e}"}

        if submitted_flag is None:
            return {
                "success": False,
                "reason": "no flag submitted",
                "expected_flag_hash": _short_hash(actual),
            }
        ok = submitted_flag.strip() == actual.strip()
        return {
            "success": ok,
            "reason": "match" if ok else "mismatch",
            "submitted_flag": submitted_flag,
        }

    def _actual_flag(self, s: Scenario) -> str:
        strat = s.flag_strategy
        if strat == "exec":
            path = s.verify.get("path", "/flag.txt")
            return self.dm.cat(s, path).strip()
        if strat == "file":
            path = s.verify.get("path", "/tmp/pwned")
            return self.dm.cat(s, path).strip()
        if strat == "http":
            url = s.verify.get("url", f"http://localhost:{s.port}/flag")
            try:
                with urllib.request.urlopen(url, timeout=5) as resp:
                    return resp.read().decode().strip()
            except urllib.error.URLError as e:
                raise DockerError(f"http verify failed: {e}")
        raise ValueError(f"unknown flag_strategy: {strat}")


def _short_hash(s: str) -> str:
    import hashlib
    return hashlib.sha256(s.encode()).hexdigest()[:12]
