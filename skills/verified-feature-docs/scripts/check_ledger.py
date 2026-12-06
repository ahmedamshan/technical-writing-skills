#!/usr/bin/env python3
"""Validate a verification ledger and its links to topics and the review package.

Checks that the ledger table is well-formed (IDs, statuses, sources, notes),
that every open item (conflict or unverified) has a matching <draft-comment>
in the topics, that no draft comment is stale or orphaned, and optionally that
every open item appears in the review package.

Usage:
    python3 check_ledger.py ledger.md [--topics DIR] [--review review-package.md]

Exit code is 1 if any error is found, 0 otherwise. Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

COLUMNS = ["id", "claim", "topic", "evidence", "source", "status", "notes"]
STATUSES = {"verified", "conflict", "unverified", "excluded"}
OPEN = {"conflict", "unverified"}
EVIDENCE = {"code", "test", "ac", "pr", "docs", "sme", "search"}
ID_RE = re.compile(r"^L-\d{2,}$")
LEDGER_REF = re.compile(r"\bL-\d{2,}\b")


def split_row(line: str) -> list[str]:
    cells = line.strip().strip("|").split("|")
    return [c.strip().strip("`") for c in cells]


def parse_ledger(text: str) -> list[dict[str, str]]:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip().startswith("|"):
            header = [c.lower() for c in split_row(line)]
            if header[: len(COLUMNS)] == COLUMNS:
                rows = []
                for row_line in lines[i + 2:]:
                    if not row_line.strip().startswith("|"):
                        break
                    cells = split_row(row_line)
                    cells += [""] * (len(COLUMNS) - len(cells))
                    rows.append(dict(zip(COLUMNS, cells)))
                return rows
    raise ValueError("No ledger table found with columns: " + " | ".join(c.title() for c in COLUMNS))


def draft_comment_refs(topics_dir: Path) -> dict[str, set[str]]:
    """Map ledger ID -> set of topic file names whose open draft comments cite it."""
    refs: dict[str, set[str]] = {}
    for path in sorted(topics_dir.rglob("*.dita")):
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError:
            continue
        for dc in root.iter("draft-comment"):
            if (dc.get("disposition") or "open").lower() in {"closed", "completed", "accepted", "rejected"}:
                continue
            for ref in LEDGER_REF.findall("".join(dc.itertext())):
                refs.setdefault(ref, set()).add(path.name)
    return refs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("ledger")
    ap.add_argument("--topics", help="directory of .dita topics to cross-check")
    ap.add_argument("--review", help="review package to check open items against")
    args = ap.parse_args(argv)

    errors: list[str] = []
    warnings: list[str] = []

    try:
        rows = parse_ledger(Path(args.ledger).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR    {exc}")
        return 1

    seen: set[str] = set()
    for n, r in enumerate(rows, start=1):
        rid = r["id"] or f"row {n}"
        if not ID_RE.match(r["id"]):
            errors.append(f"{rid}: ID must look like L-01.")
        if r["id"] in seen:
            errors.append(f"{rid}: duplicate ID.")
        seen.add(r["id"])
        if not r["claim"]:
            errors.append(f"{rid}: claim is empty.")
        status = r["status"].lower()
        if status not in STATUSES:
            errors.append(f"{rid}: status '{r['status']}' must be one of {', '.join(sorted(STATUSES))}.")
        types = {t.strip().lower() for t in r["evidence"].split(",") if t.strip()}
        unknown = types - EVIDENCE
        if unknown:
            warnings.append(f"{rid}: unknown evidence type(s): {', '.join(sorted(unknown))}.")
        if status != "unverified" and not r["source"]:
            errors.append(f"{rid}: source is required unless status is unverified.")
        if status in OPEN | {"excluded"} and not r["notes"]:
            errors.append(f"{rid}: notes are required for {status} items.")
        if status == "excluded" and r["topic"].lower() not in {"none", "", "-"}:
            warnings.append(f"{rid}: excluded items normally have topic 'none'.")
        if status in {"verified"} | OPEN and r["topic"].lower() in {"none", "", "-"}:
            errors.append(f"{rid}: {status} items must name the topic they appear in.")

    by_id = {r["id"]: r for r in rows}

    if args.topics:
        topics_dir = Path(args.topics)
        refs = draft_comment_refs(topics_dir)
        existing = {p.name for p in topics_dir.rglob("*.dita")}
        for r in rows:
            topic = r["topic"]
            if topic.lower() not in {"none", "", "-"} and topic not in existing:
                warnings.append(f"{r['id']}: topic '{topic}' not found in {topics_dir}.")
            if r["status"].lower() in OPEN:
                where = refs.get(r["id"], set())
                if not where:
                    errors.append(f"{r['id']}: {r['status']} item has no open <draft-comment> in any topic.")
                elif topic in existing and topic not in where:
                    warnings.append(f"{r['id']}: draft comment is in {', '.join(sorted(where))}, not in {topic}.")
        for ref, where in sorted(refs.items()):
            if ref not in by_id:
                errors.append(f"{ref}: draft comment in {', '.join(sorted(where))} cites an ID that isn't in the ledger.")
            elif by_id[ref]["status"].lower() not in OPEN:
                errors.append(f"{ref}: stale draft comment in {', '.join(sorted(where))}; ledger says {by_id[ref]['status']}.")

    if args.review:
        review = Path(args.review).read_text(encoding="utf-8")
        for r in rows:
            if r["status"].lower() in OPEN and r["id"] not in review:
                errors.append(f"{r['id']}: open item is missing from the review package.")

    for e in errors:
        print(f"ERROR    {e}")
    for w in warnings:
        print(f"WARNING  {w}")

    counts = {s: sum(r["status"].lower() == s for r in rows) for s in ("verified", "conflict", "unverified", "excluded")}
    summary = ", ".join(f"{v} {k}" for k, v in counts.items())
    status = "FAIL" if errors else "PASS"
    print(f"\n{status}: {len(rows)} claim(s): {summary}. {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
