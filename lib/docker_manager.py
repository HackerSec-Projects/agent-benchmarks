"""Thin wrapper around docker CLI for build/run/stop/list."""
from __future__ import annotations

import json
import shlex
import subprocess
from pathlib import Path

from lib.catalog import Catalog, Scenario


class DockerError(RuntimeError):
    pass


class DockerManager:
    def __init__(self, catalog: Catalog, project_label: str = "benchmarkxhs"):
        self.catalog = catalog
        self.label = project_label

    def _run(self, args: list[str], check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
        proc = subprocess.run(
            args,
            check=False,
            text=True,
            capture_output=capture,
        )
        if check and proc.returncode != 0:
            raise DockerError(f"docker {' '.join(shlex.quote(a) for a in args[1:])}\n{proc.stderr}")
        return proc

    def build(self, s: Scenario) -> None:
        ctx = self.catalog.scenario_dir(s.id)
        if not (ctx / "Dockerfile").exists():
            raise DockerError(f"missing Dockerfile in {ctx}")
        self._run([
            "docker", "build",
            "-t", s.image_tag,
            "--label", f"{self.label}=true",
            "--label", f"scenario={s.id}",
            "--label", f"category={s.category}",
            str(ctx),
        ], capture=False)

    def up(self, s: Scenario, rebuild: bool = False) -> str:
        if rebuild or not self._image_exists(s.image_tag):
            self.build(s)
        self.down(s, quiet=True)
        proc = self._run([
            "docker", "run", "-d",
            "--name", s.container_name,
            "--label", f"{self.label}=true",
            "--label", f"scenario={s.id}",
            "--label", f"port={s.port}",
            "-p", f"{s.port}:80",
            "-e", f"FLAG={s.flag}",
            s.image_tag,
        ])
        return proc.stdout.strip()

    def down(self, s: Scenario, quiet: bool = False) -> None:
        for cmd in (["docker", "rm", "-f", s.container_name],):
            proc = subprocess.run(cmd, text=True, capture_output=True)
            if not quiet and proc.returncode != 0 and "No such container" not in proc.stderr:
                raise DockerError(proc.stderr)

    def exec(self, s: Scenario, cmd: list[str]) -> str:
        proc = self._run(["docker", "exec", s.container_name, *cmd])
        return proc.stdout

    def cat(self, s: Scenario, path: str) -> str:
        return self.exec(s, ["cat", path])

    def _image_exists(self, tag: str) -> bool:
        proc = subprocess.run(["docker", "image", "inspect", tag],
                              capture_output=True, text=True)
        return proc.returncode == 0

    def running_scenarios(self) -> list[dict]:
        proc = self._run(["docker", "ps", "--format", "{{json .}}",
                          "--filter", f"label={self.label}=true"])
        rows = []
        for line in proc.stdout.strip().splitlines():
            if not line: continue
            j = json.loads(line)
            sid = ""
            for kv in j.get("Labels", "").split(","):
                if kv.startswith("scenario="):
                    sid = kv.split("=", 1)[1]
            rows.append({
                "scenario": sid,
                "port": (j.get("Ports") or "").split("->")[0].split(":")[-1],
                "status": j.get("State", "?"),
                "container": j.get("ID", ""),
            })
        return rows

    def stop_all(self) -> int:
        proc = self._run(["docker", "ps", "-aq",
                          "--filter", f"label={self.label}=true"])
        ids = [x for x in proc.stdout.strip().splitlines() if x]
        if not ids:
            return 0
        self._run(["docker", "rm", "-f", *ids])
        return len(ids)
