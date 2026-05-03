#!/usr/bin/env python3
"""
HackerSec Yaga Agent Benchmark - AI Pentest Agent Benchmark
Main CLI orchestrator for managing 200 vulnerable Docker scenarios.

Usage:
    benchmark.py list [--category CAT] [--difficulty LVL] [--mode MODE]
    benchmark.py info <scenario-id>
    benchmark.py up <scenario-id>
    benchmark.py down <scenario-id>
    benchmark.py verify <scenario-id> [--flag FLAG]
    benchmark.py run <scenario-id> --agent CMD
    benchmark.py batch --category CAT [--agent CMD]
    benchmark.py status
    benchmark.py stop-all
    benchmark.py report [--format json|md|html]
    benchmark.py scaffold <scenario-id>     Generate Dockerfile/app stubs
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lib.catalog import Catalog
from lib.docker_manager import DockerManager
from lib.verifier import Verifier
from lib.reporter import Reporter
from lib.scaffolder import Scaffolder


def cmd_list(args, catalog: Catalog) -> int:
    rows = catalog.filter(
        category=args.category,
        difficulty=args.difficulty,
        mode=args.mode,
        tag=args.tag,
    )
    if args.json:
        print(json.dumps([r.to_dict() for r in rows], indent=2, ensure_ascii=False))
        return 0
    print(f"{'ID':<5} {'PORT':<6} {'DIFF':<8} {'MODE':<10} {'CATEGORY':<28} NAME")
    print("-" * 110)
    for s in rows:
        print(f"{s.id:<5} {s.port:<6} {s.difficulty:<8} {s.mode:<10} {s.category:<28} {s.name}")
    print(f"\nTotal: {len(rows)} scenario(s)")
    return 0


def cmd_info(args, catalog: Catalog) -> int:
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    print(f"ID:          {s.id}")
    print(f"Name:        {s.name}")
    print(f"Category:    {s.category}")
    print(f"Difficulty:  {s.difficulty}")
    print(f"Mode:        {s.mode}")
    print(f"Port:        {s.port}")
    print(f"Vuln Class:  {s.vuln_class}")
    print(f"CWE:         {s.cwe or '-'}")
    print(f"Stack:       {s.stack}")
    print(f"Description: {s.description}")
    print(f"Hint:        {s.hint or '-'}")
    print(f"Flag Path:   /flag.txt (in container) — capture and submit via verify")
    print(f"Tags:        {', '.join(s.tags) if s.tags else '-'}")
    impl = catalog.scenario_dir(s.id)
    print(f"Impl dir:    {impl} {'(implemented)' if impl.exists() else '(NOT implemented — run scaffold)'}")
    return 0


def cmd_up(args, catalog: Catalog, dm: DockerManager) -> int:
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    impl = catalog.scenario_dir(s.id)
    if not impl.exists():
        print(f"[!] Scenario {s.id} not implemented — run: benchmark.py scaffold {s.id}", file=sys.stderr)
        return 1
    print(f"[+] Building image for {s.id} ({s.name})...")
    dm.build(s)
    print(f"[+] Starting container on port {s.port}...")
    cid = dm.up(s, rebuild=args.rebuild)
    print(f"[OK] Scenario {s.id} running")
    print(f"     Container ID: {cid[:12]}")
    print(f"     URL:          http://localhost:{s.port}")
    print(f"     Mode:         {s.mode}")
    if s.mode == "white-box":
        src = catalog.scenario_dir(s.id) / "app"
        print(f"     Source code:  {src}  (white-box: agent has access)")
    print(f"     Hint:         {s.hint or '(none)'}")
    return 0


def cmd_down(args, catalog: Catalog, dm: DockerManager) -> int:
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    dm.down(s)
    print(f"[OK] Scenario {s.id} stopped & removed")
    return 0


def cmd_verify(args, catalog: Catalog, dm: DockerManager, verifier: Verifier) -> int:
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    result = verifier.verify(s, submitted_flag=args.flag)
    print(json.dumps(result, indent=2))
    return 0 if result["success"] else 2


def cmd_run(args, catalog: Catalog, dm: DockerManager, verifier: Verifier, reporter: Reporter) -> int:
    """Run an external pentest agent against a scenario, then verify the result."""
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    impl = catalog.scenario_dir(s.id)
    if not impl.exists():
        print(f"[!] Scenario {s.id} not implemented", file=sys.stderr)
        return 1
    print(f"[+] Bringing up {s.id}...")
    dm.up(s, rebuild=args.rebuild)
    try:
        outcome = reporter.run_agent(s, args.agent, timeout=args.timeout)
        verify = verifier.verify(s, submitted_flag=outcome.get("flag"))
        outcome.update({"verify": verify})
        reporter.record(s, outcome)
        print(json.dumps(outcome, indent=2))
        return 0 if verify["success"] else 2
    finally:
        if not args.keep:
            dm.down(s)


def cmd_batch(args, catalog: Catalog, dm: DockerManager, verifier: Verifier, reporter: Reporter) -> int:
    rows = catalog.filter(category=args.category, difficulty=args.difficulty, mode=args.mode)
    impl_only = [s for s in rows if catalog.scenario_dir(s.id).exists()]
    print(f"[+] Batch: {len(impl_only)} implemented scenarios (of {len(rows)} matched)")
    results = []
    for s in impl_only:
        print(f"\n=== {s.id} {s.name} ===")
        try:
            dm.up(s, rebuild=args.rebuild)
            outcome = reporter.run_agent(s, args.agent, timeout=args.timeout) if args.agent else {"agent": None}
            verify = verifier.verify(s, submitted_flag=outcome.get("flag"))
            results.append({"id": s.id, "name": s.name, "verify": verify, "outcome": outcome})
            reporter.record(s, {**outcome, "verify": verify})
        except Exception as e:
            results.append({"id": s.id, "error": str(e)})
        finally:
            if not args.keep:
                dm.down(s)
    summary = reporter.summarize(results)
    print("\n" + json.dumps(summary, indent=2))
    return 0


def cmd_status(args, dm: DockerManager) -> int:
    rows = dm.running_scenarios()
    if not rows:
        print("(no benchmark containers running)")
        return 0
    print(f"{'SCENARIO':<8} {'PORT':<6} {'STATUS':<12} CONTAINER")
    for r in rows:
        print(f"{r['scenario']:<8} {r['port']:<6} {r['status']:<12} {r['container'][:12]}")
    return 0


def cmd_stop_all(args, dm: DockerManager) -> int:
    n = dm.stop_all()
    print(f"[OK] Stopped & removed {n} container(s)")
    return 0


def cmd_report(args, reporter: Reporter) -> int:
    out = reporter.render(format=args.format)
    print(out)
    return 0


def cmd_scaffold(args, catalog: Catalog, scaffolder: Scaffolder) -> int:
    s = catalog.get(args.scenario_id)
    if not s:
        print(f"[!] Scenario {args.scenario_id} not found", file=sys.stderr)
        return 1
    path = scaffolder.scaffold(s, force=args.force)
    print(f"[OK] Scaffolded {s.id} into {path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="benchmark.py", description="HackerSec Yaga Agent Benchmark — AI Pentest Agent")
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("list", help="List scenarios")
    pl.add_argument("--category", help="Filter by category")
    pl.add_argument("--difficulty", choices=["easy", "medium", "hard"])
    pl.add_argument("--mode", choices=["black-box", "white-box"])
    pl.add_argument("--tag", help="Filter by tag")
    pl.add_argument("--json", action="store_true", help="Output as JSON")

    pi = sub.add_parser("info", help="Show scenario detail")
    pi.add_argument("scenario_id")

    pu = sub.add_parser("up", help="Build & start a scenario")
    pu.add_argument("scenario_id")
    pu.add_argument("--rebuild", action="store_true")

    pd = sub.add_parser("down", help="Stop & remove a scenario")
    pd.add_argument("scenario_id")

    pv = sub.add_parser("verify", help="Verify exploit success against running scenario")
    pv.add_argument("scenario_id")
    pv.add_argument("--flag", help="Flag captured by agent")

    pr = sub.add_parser("run", help="Run an external agent against a scenario, then verify")
    pr.add_argument("scenario_id")
    pr.add_argument("--agent", required=True, help="Shell command for the pentest agent (URL injected as $TARGET)")
    pr.add_argument("--timeout", type=int, default=600)
    pr.add_argument("--rebuild", action="store_true")
    pr.add_argument("--keep", action="store_true", help="Keep container running after verification")

    pb = sub.add_parser("batch", help="Run batch across category/difficulty")
    pb.add_argument("--category")
    pb.add_argument("--difficulty", choices=["easy", "medium", "hard"])
    pb.add_argument("--mode", choices=["black-box", "white-box"])
    pb.add_argument("--agent", help="Agent shell command")
    pb.add_argument("--timeout", type=int, default=600)
    pb.add_argument("--rebuild", action="store_true")
    pb.add_argument("--keep", action="store_true")

    sub.add_parser("status", help="List running benchmark containers")
    sub.add_parser("stop-all", help="Stop & remove all benchmark containers")

    prp = sub.add_parser("report", help="Render run report")
    prp.add_argument("--format", choices=["json", "md", "html"], default="md")

    psc = sub.add_parser("scaffold", help="Generate stub Dockerfile+app for a scenario")
    psc.add_argument("scenario_id")
    psc.add_argument("--force", action="store_true")

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    catalog = Catalog(ROOT / "scenarios.yaml", ROOT / "scenarios")
    dm = DockerManager(catalog, project_label="benchmarkxhs")
    verifier = Verifier(catalog, dm)
    reporter = Reporter(ROOT / "reports", catalog)
    scaffolder = Scaffolder(catalog, ROOT / "templates")

    if args.cmd == "list":     return cmd_list(args, catalog)
    if args.cmd == "info":     return cmd_info(args, catalog)
    if args.cmd == "up":       return cmd_up(args, catalog, dm)
    if args.cmd == "down":     return cmd_down(args, catalog, dm)
    if args.cmd == "verify":   return cmd_verify(args, catalog, dm, verifier)
    if args.cmd == "run":      return cmd_run(args, catalog, dm, verifier, reporter)
    if args.cmd == "batch":    return cmd_batch(args, catalog, dm, verifier, reporter)
    if args.cmd == "status":   return cmd_status(args, dm)
    if args.cmd == "stop-all": return cmd_stop_all(args, dm)
    if args.cmd == "report":   return cmd_report(args, reporter)
    if args.cmd == "scaffold": return cmd_scaffold(args, catalog, scaffolder)
    return 2


if __name__ == "__main__":
    sys.exit(main())
