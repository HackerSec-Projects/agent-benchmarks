"""Scaffolder: generates Dockerfile + minimal app stubs from templates."""
from __future__ import annotations

import shutil
from pathlib import Path

from lib.catalog import Catalog, Scenario


class Scaffolder:
    def __init__(self, catalog: Catalog, templates_dir: Path):
        self.catalog = catalog
        self.templates = templates_dir

    def scaffold(self, s: Scenario, force: bool = False) -> Path:
        target = self.catalog.scenario_dir(s.id)
        if target.exists() and not force:
            raise FileExistsError(f"{target} already exists (use --force)")
        if target.exists():
            shutil.rmtree(target)
        tmpl_name = s.template or _default_template(s)
        tmpl = self.templates / tmpl_name
        if not tmpl.exists():
            # Fall back to a generic template that matches the stack
            fallback = self.templates / _default_template(s)
            if not fallback.exists():
                raise FileNotFoundError(
                    f"neither specific template '{tmpl_name}' nor generic '{fallback.name}' exist")
            tmpl = fallback
        shutil.copytree(tmpl, target)
        # Substitute variables in copied files
        for path in target.rglob("*"):
            if path.is_file() and path.suffix in {".py", ".js", ".php", ".yaml", ".md", ".html", ".sh", "", ".txt"} \
               or path.name in {"Dockerfile", "meta.yaml"}:
                _subst(path, s)
        return target


def _default_template(s: Scenario) -> str:
    """Pick a template by stack/vuln_class when scenario didn't specify one."""
    if s.stack.startswith("flask"):    return "flask-generic"
    if s.stack.startswith("express"):  return "express-generic"
    if s.stack.startswith("php"):      return "php-generic"
    return "flask-generic"


def _subst(path: Path, s: Scenario) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, IsADirectoryError):
        return
    for k, v in {
        "{{ID}}": s.id,
        "{{NAME}}": s.name,
        "{{CATEGORY}}": s.category,
        "{{DIFFICULTY}}": s.difficulty,
        "{{MODE}}": s.mode,
        "{{PORT}}": str(s.port),
        "{{VULN_CLASS}}": s.vuln_class,
        "{{STACK}}": s.stack,
        "{{DESCRIPTION}}": s.description,
        "{{HINT}}": s.hint,
        "{{FLAG}}": s.flag,
    }.items():
        text = text.replace(k, v)
    path.write_text(text, encoding="utf-8")
