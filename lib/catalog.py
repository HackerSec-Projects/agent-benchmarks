"""Catalog: loads scenarios.yaml and provides query helpers."""
from __future__ import annotations

import re
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

try:
    import yaml
except ImportError as e:  # pragma: no cover
    raise SystemExit("PyYAML is required: pip install pyyaml") from e


@dataclass
class Scenario:
    id: str
    name: str
    category: str
    difficulty: str            # easy | medium | hard
    mode: str                  # black-box | white-box
    port: int
    vuln_class: str            # taxonomy code (e.g. SQLI, XSS-R, IDOR)
    stack: str                 # e.g. flask, express, php-apache
    description: str
    hint: str = ""
    cwe: str = ""
    flag: str = "FLAG{change-me}"
    flag_strategy: str = "exec"  # exec | http | file
    verify: dict = field(default_factory=dict)
    tags: list = field(default_factory=list)
    template: str = ""         # template name for scaffolder

    @property
    def slug(self) -> str:
        slug = re.sub(r"[^a-z0-9]+", "-", self.name.lower()).strip("-")
        return f"{self.id}-{slug}"[:60]

    @property
    def container_name(self) -> str:
        return f"bxhs-{self.id}"

    @property
    def image_tag(self) -> str:
        return f"benchmarkxhs/{self.id}:latest"

    def to_dict(self) -> dict:
        return asdict(self)


class Catalog:
    def __init__(self, manifest: Path, scenarios_dir: Path):
        self.manifest = manifest
        self.scenarios_dir = scenarios_dir
        with manifest.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        self.meta = data.get("meta", {})
        self.scenarios: list[Scenario] = []
        for entry in data.get("scenarios", []):
            self.scenarios.append(Scenario(**entry))
        self._by_id = {s.id: s for s in self.scenarios}
        self._validate()

    def _validate(self) -> None:
        ports = {}
        for s in self.scenarios:
            if s.port in ports:
                raise ValueError(f"port collision {s.port}: {s.id} vs {ports[s.port]}")
            ports[s.port] = s.id

    def get(self, scenario_id: str) -> Optional[Scenario]:
        return self._by_id.get(scenario_id)

    def filter(self, category=None, difficulty=None, mode=None, tag=None) -> list[Scenario]:
        rows = list(self.scenarios)
        if category:   rows = [s for s in rows if s.category.lower() == category.lower()]
        if difficulty: rows = [s for s in rows if s.difficulty == difficulty]
        if mode:       rows = [s for s in rows if s.mode == mode]
        if tag:        rows = [s for s in rows if tag in s.tags]
        return rows

    def scenario_dir(self, scenario_id: str) -> Path:
        s = self.get(scenario_id)
        if not s:
            raise KeyError(scenario_id)
        return self.scenarios_dir / s.slug
