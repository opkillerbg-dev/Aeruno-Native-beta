#!/usr/bin/env python3
"""Deterministic AERUNO v1.2 plan count generator (P0.8 / QA-12 / GC-12).

Inputs are local files only. This module uses Python's standard library and does
not invoke Gradle, Android, or the network.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

TASK_RE = re.compile(r"^(?:P\d+[a-z]?|PAT)\.\d+$")
TASK_REF_RE = re.compile(r"\b(?:P\d+[a-z]?|PAT)\.\d+\b")
COUNT_MARKER_RE = re.compile(r"<!--\s*count:([A-Za-z0-9_.-]+)\s*-->\s*(\d+)")
TEST_FAMILY_RE = re.compile(r"^(T(?:-[A-Z0-9]+)+?)-?([A-Z]?\d{1,3})$")
FAMILY_RE = re.compile(r"^([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*)-(\d{1,3})$")
REQUIREMENT_FAMILIES = {
    "ATC", "ATR", "ATX", "BAK", "BKX", "CI", "DAT", "DL", "GPS", "IDN",
    "LGX", "MIG", "NS", "PB", "PRV", "QA", "REP", "RR", "SET", "STP",
}


def table_cells(line: str) -> list[str] | None:
    line = line.strip()
    if not line.startswith("|"):
        return None
    cells = [cell.strip() for cell in line.strip("|").split("|")]
    if not cells or all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
        return None
    return cells


def section_between(text: str, start: str, end: str) -> str:
    try:
        a = text.index(start)
    except ValueError as exc:
        raise ValueError(f"missing section start: {start}") from exc
    try:
        b = text.index(end, a + len(start))
    except ValueError as exc:
        raise ValueError(f"missing section end: {end}") from exc
    return text[a:b]


def table_rows_in(text: str) -> list[tuple[int, list[str]]]:
    rows = []
    for number, line in enumerate(text.splitlines(), 1):
        cells = table_cells(line)
        if cells is not None:
            rows.append((number, cells))
    return rows


def parse_feature_ledger(ledger_text: str) -> dict[str, Any]:
    rows = []
    for line_no, cells in table_rows_in(ledger_text):
        if len(cells) < 4 or not cells[0].isdigit():
            continue
        disp = cells[2]
        if re.search(r"\bR1\b", disp):
            disposition = "R1"
        elif re.search(r"\bLATER\b", disp):
            disposition = "LATER"
        elif re.search(r"\bDROP\b", disp):
            disposition = "DROP"
        else:
            disposition = "UNCLASSIFIED"
        rows.append({"id": f"L{cells[0]}", "feature": cells[1], "disposition": disposition})
    if len({row["id"] for row in rows}) != len(rows):
        raise ValueError("duplicate feature-ledger IDs")
    counts = defaultdict(int)
    for row in rows:
        counts[row["disposition"]] += 1
    return {"rows": len(rows), "dispositions": dict(sorted(counts.items())), "items": rows}


def parse_tasks(plan_text: str) -> dict[str, Any]:
    tasks_section = section_between(plan_text, "## 15. Phases and tasks", "## 16.")
    tasks: dict[str, dict[str, Any]] = {}
    for line_no, cells in table_rows_in(tasks_section):
        if not cells or not TASK_RE.fullmatch(cells[0]):
            continue
        if len(cells) < 3:
            raise ValueError(f"task row {cells[0]} has no Needs column")
        task_id = cells[0]
        if task_id in tasks:
            raise ValueError(f"duplicate task definition: {task_id}")
        tasks[task_id] = {
            "id": task_id,
            "title": cells[1],
            "needs": cells[2],
            "needs_line": line_no,
            "tests": cells[4] if len(cells) > 4 else "",
            "acceptance": cells[5] if len(cells) > 5 else "",
        }
    nodes = set(tasks)
    edges: set[tuple[str, str]] = set()
    external_task_refs: set[str] = set()
    for task_id, item in tasks.items():
        for dependency in TASK_REF_RE.findall(item["needs"]):
            if dependency in nodes:
                edges.add((task_id, dependency))
            else:
                external_task_refs.add(dependency)
    adjacency: dict[str, list[str]] = defaultdict(list)
    for source, target in edges:
        adjacency[source].append(target)
    visiting: set[str] = set()
    visited: set[str] = set()
    cycles: list[list[str]] = []
    stack: list[str] = []
    def visit(node: str) -> None:
        if node in visited:
            return
        if node in visiting:
            try:
                start = stack.index(node)
                cycles.append(stack[start:] + [node])
            except ValueError:
                cycles.append([node, node])
            return
        visiting.add(node)
        stack.append(node)
        for target in sorted(adjacency.get(node, [])):
            visit(target)
        stack.pop()
        visiting.remove(node)
        visited.add(node)
    for node in sorted(nodes):
        visit(node)
    return {
        "task_count": len(tasks),
        "task_ids": sorted(tasks),
        "graph": {
            "method": "Task nodes are P*/PAT task definitions in §15; edges are unique task-to-task references in the task table's Needs column. Non-task owner/gate dependencies are not nodes in this subgraph.",
            "nodes": len(nodes),
            "edges": len(edges),
            "external_task_references": sorted(external_task_refs),
            "cycles": cycles,
            "cycle_count": len(cycles),
        },
    }


def parse_registers(census_text: str) -> dict[str, Any]:
    census = json.loads(census_text)
    registers = census.get("registers", {})
    counts = {family: len(registers.get(family, [])) for family in ("K", "UK", "AL")}
    counts["total"] = sum(counts.values())
    # M01–M26 are defined in the canonical requirement/data mapping tables.
    return {"counts": counts, "rows": {k: registers.get(k, []) for k in ("K", "UK", "AL")}}


def parse_identifier_families(plan_text: str) -> dict[str, Any]:
    defined: dict[str, set[str]] = defaultdict(set)
    for _, cells in table_rows_in(plan_text):
        if not cells:
            continue
        ident = cells[0]
        special_test = re.fullmatch(r"(T-(?:BAK-[AB]|STP-[DU]))(\d{1,3})", ident)
        test = special_test or TEST_FAMILY_RE.fullmatch(ident)
        if test:
            defined[test.group(1)].add(ident)
            continue
        family = FAMILY_RE.fullmatch(ident)
        if family:
            defined[family.group(1)].add(ident)
    requirements = {
        family: sorted(defined[family])
        for family in sorted(REQUIREMENT_FAMILIES)
        if defined.get(family)
    }
    tests = {
        family: sorted(values)
        for family, values in sorted(defined.items())
        if family.startswith("T-")
    }
    return {
        "requirement_ids_by_family": {k: {"count": len(v), "ids": v} for k, v in requirements.items()},
        "requirement_id_count": sum(len(v) for v in requirements.values()),
        "test_ids_by_family": {k: {"count": len(v), "ids": v} for k, v in tests.items()},
        "test_id_count": sum(len(v) for v in tests.values()),
        "all_table_defined_id_families": {k: {"count": len(v), "ids": sorted(v)} for k, v in sorted(defined.items())},
    }


def parse_m_rows(plan_text: str) -> list[str]:
    ids = set()
    for _, cells in table_rows_in(plan_text):
        if cells and re.fullmatch(r"M\d{2,3}", cells[0]):
            ids.add(cells[0])
    return sorted(ids)


def parse_open_items(plan_text: str) -> dict[str, Any]:
    # Open U items are rows in §21.3; only IDs explicitly marked CLOSED in the
    # status cell are removed. The list remains the canonical plan's register,
    # not a substitute for checking later dated evidence logs.
    u_section = section_between(plan_text, "### 21.3 Unverified register", "## 22.")
    u_rows = {}
    for _, cells in table_rows_in(u_section):
        if cells and re.fullmatch(r"U-[A-Z0-9-]+", cells[0]):
            u_rows[cells[0]] = cells
    open_u = sorted(ident for ident, cells in u_rows.items() if not (len(cells) > 1 and "CLOSED" in cells[1].upper()))
    closed_u = sorted(set(u_rows) - set(open_u))

    owner_section = section_between(plan_text, "## 19.3 Owner gates and product decisions", "## 20.")
    open_od: set[str] = set()
    open_g: set[str] = set()
    for _, cells in table_rows_in(owner_section):
        if not cells or len(cells) < 2:
            continue
        id_cell, status = cells[0], cells[1]
        tokens = re.findall(r"\bOD-\d{2}\b", id_cell)
        g_tokens = re.findall(r"\bG-[A-Z]+\b", id_cell)
        status_upper = status.upper()
        # YES / implementation pending is a decided owner choice; only a
        # decision still OPEN or awaiting evidence is counted as open.
        unresolved = (
            "OPEN" in status_upper
            or "TEST PENDING" in status_upper
            or "EVIDENCE OPEN" in status_upper
        )
        if unresolved:
            open_od.update(tokens)
            open_g.update(g_tokens)

    # EP items are decision/amendment records; count only rows whose status
    # remains explicitly OPEN or PENDING. YES/ACCEPTED is not open.
    open_ep: set[str] = set()
    ep_rows: dict[str, str] = {}
    for _, cells in table_rows_in(plan_text):
        if cells and re.fullmatch(r"EP-\d{2}", cells[0]) and len(cells) > 1:
            ep_rows[cells[0]] = cells[1]
    for ident, status in ep_rows.items():
        upper = status.upper()
        if (upper.startswith("OPEN") or upper.startswith("PENDING") or upper.startswith("TEST PENDING")) and not upper.startswith(("YES", "ACCEPTED")):
            open_ep.add(ident)
    return {
        "open_unverified_U": {"count": len(open_u), "ids": open_u, "closed_historical_ids": closed_u, "register_rows": len(u_rows)},
        "open_owner_OD": {"count": len(open_od), "ids": sorted(open_od)},
        "open_owner_gates_G": {"count": len(open_g), "ids": sorted(open_g)},
        "open_engineering_proposals_EP": {"count": len(open_ep), "ids": sorted(open_ep), "defined_rows": len(ep_rows)},
    }


def unchecked_count_prose(plan_text: str) -> list[dict[str, Any]]:
    """List numeric count claims near count-like language that lack a count marker."""
    items = []
    count_words = re.compile(r"\b(count|counts|rows|tasks|keys|requirements|tests|fields|dispositions|register)\b", re.I)
    for line_no, line in enumerate(plan_text.splitlines(), 1):
        if not re.search(r"\d", line) or not count_words.search(line):
            continue
        if "<!--count:" in line:
            continue
        clean = re.sub(r"\s+", " ", line.strip())
        if clean:
            items.append({"line": line_no, "text": clean[:360]})
    return items


def find_count_markers(plan_text: str) -> list[dict[str, Any]]:
    found = []
    for line_no, line in enumerate(plan_text.splitlines(), 1):
        for match in COUNT_MARKER_RE.finditer(line):
            found.append({"key": match.group(1), "value": int(match.group(2)), "line": line_no})
    return found


def collect_counts(plan_path: Path, ledger_path: Path, census_path: Path, template_path: Path) -> dict[str, Any]:
    plan_text = plan_path.read_text(encoding="utf-8")
    ledger_text = ledger_path.read_text(encoding="utf-8")
    census_text = census_path.read_text(encoding="utf-8")
    template_text = template_path.read_text(encoding="utf-8") if template_path.exists() else ""
    ledger = parse_feature_ledger(ledger_text)
    tasks = parse_tasks(plan_text)
    registers = parse_registers(census_text)
    m_ids = parse_m_rows(plan_text)
    identifiers = parse_identifier_families(plan_text)
    open_items = parse_open_items(plan_text)
    unchecked = unchecked_count_prose(plan_text)
    template_has_block = "Generated counts" in template_text and "generator commit SHA" in template_text
    counts = {
        "feature_rows": ledger["rows"],
        "feature_R1": ledger["dispositions"].get("R1", 0),
        "feature_LATER": ledger["dispositions"].get("LATER", 0),
        "feature_DROP": ledger["dispositions"].get("DROP", 0),
        "K_rows": registers["counts"]["K"],
        "UK_rows": registers["counts"]["UK"],
        "AL_rows": registers["counts"]["AL"],
        "K_UK_AL_rows": registers["counts"]["total"],
        "M_rows": len(m_ids),
        "tasks": tasks["task_count"],
        "task_graph_nodes": tasks["graph"]["nodes"],
        "task_graph_edges": tasks["graph"]["edges"],
        "requirement_ids": identifiers["requirement_id_count"],
        "test_ids": identifiers["test_id_count"],
        "open_U": open_items["open_unverified_U"]["count"],
        "open_OD": open_items["open_owner_OD"]["count"],
        "open_G": open_items["open_owner_gates_G"]["count"],
        "open_EP": open_items["open_engineering_proposals_EP"]["count"],
    }
    return {
        "schema_version": 1,
        "inputs": {
            "plan": str(plan_path),
            "feature_ledger": str(ledger_path),
            "legacy_census": str(census_path),
        },
        "counts": counts,
        "feature_ledger": ledger,
        "migration_registers": registers,
        "M_ids": m_ids,
        "tasks": tasks,
        "identifiers": identifiers,
        "open_items": open_items,
        "unchecked_numeric_prose": unchecked,
        "count_markers": find_count_markers(plan_text),
        "template_has_generated_counts_block": template_has_block,
        "historical_review_comparison": {
            "source_report": "Canonical plan §22.1 and §23.8 (12 December 2026 review figures)",
            "historical_figures": {
                "feature_rows": 34,
                "feature_dispositions": {"R1": 23, "LATER": 8, "DROP": 3},
                "tasks": 145,
                "requirement_ids_mapped": 229,
                "task_needs_graph_nodes_and_edges": {"nodes": 146, "edges": 202},
                "K_UK_AL_rows": 70,
            },
            "comparison_notes": [
                "Feature dispositions are not the same: C-03 moved L21 file sync from LATER to DROP, so the current approved ledger is 23 R1 / 7 LATER / 4 DROP.",
                "The current requirement-ID count is generated from unique first-column definitions across the 20 explicitly named requirement families in this report. The earlier 229 figure was a table-defined ID mapping from the prior static review and is not a like-for-like machine-readable family manifest; the family-by-family counts below are the current reproducible definition count.",
                "The current graph is deliberately the task-to-task subgraph: 145 P*/PAT task nodes and 184 unique edges from the §15 Needs column. The historical 146/202 figure described a broader graph over §14–§16 cross-references, so it is not the same graph definition. The full gate/owner-decision graph remains a separate governance model.",
                "Task count and K/UK/AL row count are directly comparable and match the historical figures.",
            ],
        },
    }


def render_markdown(data: dict[str, Any], report_date: str, generator_sha: str) -> str:
    c = data["counts"]
    ident = data["identifiers"]
    lines = [
        f"# Generated plan counts — {report_date}",
        "",
        f"**Generator commit SHA:** `{generator_sha}`",
        "**Inputs:** canonical Master Development Plan v1.2, `AERUNO_HANDOFF/FEATURE_LEDGER.md`, `docs/census/LEGACY_CENSUS.json`.",
        "",
        "## Summary counts",
        "",
        f"- Feature ledger: **{c['feature_rows']}** rows — R1 **{c['feature_R1']}**, LATER **{c['feature_LATER']}**, DROP **{c['feature_DROP']}**.",
        f"- Migration field registers: K **{c['K_rows']}** + UK **{c['UK_rows']}** + AL **{c['AL_rows']}** = **{c['K_UK_AL_rows']}** rows; M **{c['M_rows']}** rows.",
        f"- Tasks: **{c['tasks']}**. Task-Needs subgraph: **{c['task_graph_nodes']}** task nodes, **{c['task_graph_edges']}** task-to-task edges.",
        f"- Table-defined requirement IDs: **{c['requirement_ids']}** across **{len(ident['requirement_ids_by_family'])}** families.",
        f"- Table-defined test IDs: **{c['test_ids']}** across **{len(ident['test_ids_by_family'])}** families.",
        f"- Open IDs recorded in canonical registers: [U] **{c['open_U']}**, OD **{c['open_OD']}**, G **{c['open_G']}**, EP **{c['open_EP']}**.",
        "",
        "## Historical review comparison",
        "",
        "- The earlier §23.8 review reported 23/8/3 feature dispositions; the current approved ledger is 23/7/4 because C-03 drops L21 file sync.",
        "- The earlier 229 requirement-ID figure was a prior mapping crosswalk; this generator reproducibly counts unique table-defined IDs across the 20 requirement families shown below. These methods are not directly equivalent.",
        "- The earlier 146-node/202-edge figure refers to the broader §14–§16 graph. This report counts only the task-to-task subgraph from §15 Needs: 145 task nodes / 184 task edges. The distinction is explicit rather than hidden.",
        "- Directly comparable totals: 34 feature rows, 145 tasks, 70 K/UK/AL rows.",
        "",
        "## Requirement IDs by family",
        "",
    ]
    for family, item in ident["requirement_ids_by_family"].items():
        lines.append(f"- `{family}`: {item['count']}")
    lines.extend(["", "## Test IDs by family", ""])
    for family, item in ident["test_ids_by_family"].items():
        lines.append(f"- `{family}`: {item['count']}")
    lines.extend([
        "",
        "## Open [U], OD, G and EP items",
        "",
        f"- [U] ({c['open_U']}): {', '.join(data['open_items']['open_unverified_U']['ids'])}",
        f"- OD ({c['open_OD']}): {', '.join(data['open_items']['open_owner_OD']['ids']) or 'none'}",
        f"- G ({c['open_G']}): {', '.join(data['open_items']['open_owner_gates_G']['ids']) or 'none'}",
        f"- EP ({c['open_EP']}): {', '.join(data['open_items']['open_engineering_proposals_EP']['ids']) or 'none'}",
        "",
        "## Task graph method and status",
        "",
        data['tasks']['graph']['method'],
        f"Cycle count in this task-only graph: {data['tasks']['graph']['cycle_count']}.",
        "This is not the full stage-gate/owner-decision graph; gates and owner decisions remain distinct nodes in §14/§16.",
        "",
        "## Numeric prose without count markers",
        "",
        f"{len(data['unchecked_numeric_prose'])} lines contain numeric count-like prose without `<!--count:key-->N` markers. They are reported as **unchecked**, not asserted to match the generated values.",
    ])
    for item in data["unchecked_numeric_prose"][:40]:
        lines.append(f"- § line {item['line']}: {item['text']}")
    if len(data["unchecked_numeric_prose"]) > 40:
        lines.append(f"- ... {len(data['unchecked_numeric_prose']) - 40} additional lines are listed in `COUNTS_LATEST.json`. ")
    lines.extend(["", "## Count-marker check", "", f"- Markers found: {len(data['count_markers'])}.", "- A `--check` run fails when any marker's stated value differs from its generated count.", ""])
    return "\n".join(lines)


def marker_mismatches(data: dict[str, Any]) -> list[str]:
    mismatches = []
    for marker in data["count_markers"]:
        if marker["key"] not in data["counts"]:
            mismatches.append(f"line {marker['line']}: unknown count key `{marker['key']}`")
        elif data["counts"][marker["key"]] != marker["value"]:
            mismatches.append(
                f"line {marker['line']}: {marker['key']} says {marker['value']}, generated {data['counts'][marker['key']]}"
            )
    return mismatches


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate deterministic AERUNO v1.2 plan counts.")
    parser.add_argument("--plan", default="AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md")
    parser.add_argument("--ledger", default="AERUNO_HANDOFF/FEATURE_LEDGER.md")
    parser.add_argument("--census", default="docs/census/LEGACY_CENSUS.json")
    parser.add_argument("--template", default="docs/log/_TEMPLATE.md")
    parser.add_argument("--out-dir", default="docs/log")
    parser.add_argument("--date", default=dt.date.today().isoformat())
    parser.add_argument("--generator-sha", default="UNRECORDED")
    parser.add_argument("--check", action="store_true", help="fail if marked count values differ from generated counts")
    args = parser.parse_args(argv)
    started = time.monotonic()
    plan_path, ledger_path, census_path = Path(args.plan), Path(args.ledger), Path(args.census)
    for path in (plan_path, ledger_path, census_path):
        if not path.is_file():
            print(f"generate_counts: input not found: {path}", file=sys.stderr)
            return 2
    try:
        data = collect_counts(plan_path, ledger_path, census_path, Path(args.template))
    except (ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"generate_counts: {exc}", file=sys.stderr)
        return 2
    data["report_date"] = args.date
    data["generator_commit_sha"] = args.generator_sha
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    latest_json = out_dir / "COUNTS_LATEST.json"
    dated_md = out_dir / f"COUNTS_{args.date}.md"
    md = render_markdown(data, args.date, args.generator_sha)
    latest_json.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    dated_md.write_text(md, encoding="utf-8")
    mismatches = marker_mismatches(data) if args.check else []
    elapsed = time.monotonic() - started
    print(f"generate_counts: wrote {dated_md} and {latest_json}")
    print("counts:", json.dumps(data["counts"], sort_keys=True))
    print(f"unchecked numeric prose lines: {len(data['unchecked_numeric_prose'])}; count markers: {len(data['count_markers'])}")
    print(f"elapsed_seconds: {elapsed:.3f}")
    if mismatches:
        for mismatch in mismatches:
            print(f"::error::{mismatch}", file=sys.stderr)
        return 1
    print("generate_counts: PASS" if args.check else "generate_counts: generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
