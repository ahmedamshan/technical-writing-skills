#!/usr/bin/env python3
"""Check DITA topics against the verified-feature-docs authoring rules.

Checks structure (well-formed XML, topic type, id, title, short description),
task rules (one command per step, a result), semantic markup, house style,
retrieval-readiness, and lists open <draft-comment> markers.

Usage:
    python3 check_dita.py PATH [PATH ...] [--strict] [--format text|json]

PATH can be a .dita file or a directory (searched recursively).
Exit code is 1 if any error is found, 0 otherwise. With --strict, open draft
comments count as errors, which is useful as a pre-publish gate.

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, asdict
from pathlib import Path

TOPIC_TYPES = {"concept", "task", "reference", "troubleshooting", "topic", "glossentry"}
ID_PATTERN = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
LEDGER_ID = re.compile(r"\bL-\d{2,}\b")
SKIP_TEXT_IN = {"draft-comment", "codeblock", "codeph", "userinput", "systemoutput", "msgph", "filepath"}

STYLE_RULES = [
    (re.compile(r"\bclick(?:s|ed|ing)?\b", re.I), "style", "Use 'select' instead of 'click'."),
    (re.compile(r"\be\.g\.", re.I), "style", "Use 'for example' instead of 'e.g.'."),
    (re.compile(r"\bi\.e\.", re.I), "style", "Use 'that is' instead of 'i.e.'."),
    (re.compile(r"\betc\.", re.I), "style", "Avoid 'etc.'; name the items or say 'such as'."),
    (re.compile(r"\bplease\b", re.I), "style", "Avoid 'please' in instructions."),
    (re.compile(r"\b(?:simply|easily)\b", re.I), "style", "Avoid 'simply' and 'easily'."),
    (re.compile(r"\bsee (?:above|below)\b|\bas (?:described|mentioned) (?:above|earlier|below)\b|\bthe following section\b", re.I),
     "retrieval", "Topics must stand alone; avoid references to 'above' or 'below'."),
]


@dataclass
class Finding:
    severity: str  # error | warning | info
    file: str
    rule: str
    message: str


def local(tag: str) -> str:
    """Strip any namespace from a tag name."""
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def text_of(elem: ET.Element, skip: set[str] | None = None) -> str:
    """All text inside elem, optionally skipping some child elements' content."""
    skip = skip or set()
    parts: list[str] = []

    def walk(e: ET.Element) -> None:
        if local(e.tag) in skip:
            if e.tail:
                parts.append(e.tail)
            return
        if e.text:
            parts.append(e.text)
        for child in e:
            walk(child)
        if e is not elem and e.tail:
            parts.append(e.tail)

    walk(elem)
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def sentence_count(text: str) -> int:
    return len([s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip()) if s])


def check_file(path: Path, strict: bool) -> list[Finding]:
    f = str(path)
    out: list[Finding] = []

    def add(sev: str, rule: str, msg: str) -> None:
        out.append(Finding(sev, f, rule, msg))

    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        add("error", "well-formed", f"Not well-formed XML: {exc}")
        return out

    rtype = local(root.tag)
    if rtype not in TOPIC_TYPES:
        add("error", "topic-type", f"Root element <{rtype}> is not a supported topic type.")
        return out

    topic_id = root.get("id")
    if not topic_id:
        add("error", "id", "Topic has no id attribute.")
    else:
        if not ID_PATTERN.match(topic_id):
            add("warning", "id", f"id '{topic_id}' should be lowercase and hyphenated.")
        if topic_id != path.stem:
            add("warning", "id", f"id '{topic_id}' does not match the file name '{path.stem}'.")

    title_el = root.find("title")
    title = text_of(title_el) if title_el is not None else ""
    if not title:
        add("error", "title", "Topic has no title.")
    elif title.endswith("."):
        add("warning", "title", "Titles don't end with a period.")

    sd_el = root.find("shortdesc")
    if sd_el is None or not text_of(sd_el, SKIP_TEXT_IN):
        add("error", "shortdesc", "Topic has no short description.")
    else:
        sd = text_of(sd_el, SKIP_TEXT_IN)
        if not 50 <= len(sd) <= 250:
            add("warning", "shortdesc", f"Short description is {len(sd)} characters; aim for 50 to 250.")
        if sentence_count(sd) > 2:
            add("warning", "shortdesc", "Short description has more than two sentences.")
        if re.match(r"^(this|the following) (topic|section|page|article)\b", sd, re.I):
            add("warning", "shortdesc", "Don't start the short description with 'This topic...'; say what the user can do.")
        if title and sd.lower().rstrip(".") == title.lower():
            add("warning", "shortdesc", "Short description repeats the title.")

    if rtype == "task":
        steps = root.findall(".//steps/step") + root.findall(".//steps-unordered/step")
        if not steps:
            add("error", "task-steps", "Task has no steps.")
        for i, step in enumerate(steps, start=1):
            cmds = step.findall("cmd")
            if len(cmds) != 1:
                add("error", "task-cmd", f"Step {i} has {len(cmds)} <cmd> elements; use exactly one.")
                continue
            cmd_text = text_of(cmds[0], SKIP_TEXT_IN)
            if sentence_count(cmd_text) > 1:
                add("warning", "task-cmd", f"Step {i} command has more than one sentence; move detail to <info>.")
        if root.find(".//taskbody/result") is None:
            add("warning", "task-result", "Task has no <result>; tell the user what they now see or can do.")

    for tag in ("b", "i", "u"):
        n = len(root.findall(f".//{tag}"))
        if n:
            add("warning", "markup", f"{n} <{tag}> element(s); use semantic markup such as <uicontrol>.")

    body_text = text_of(root, SKIP_TEXT_IN)
    for pattern, rule, msg in STYLE_RULES:
        hits = pattern.findall(body_text)
        if hits:
            add("warning", rule, f"{msg} ({len(hits)} occurrence(s))")

    for dc in root.iter("draft-comment"):
        if (dc.get("disposition") or "open").lower() in {"closed", "completed", "accepted", "rejected"}:
            continue
        ids = LEDGER_ID.findall(text_of(dc))
        label = ", ".join(ids) if ids else "no ledger ID"
        sev = "error" if strict else "info"
        add(sev, "draft-comment", f"Open draft comment ({label}): {text_of(dc)[:100]}")
        if not ids:
            add("warning", "draft-comment", "Draft comment doesn't reference a ledger ID (L-01 style).")

    return out


def collect(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for p in map(Path, paths):
        if p.is_dir():
            files.extend(sorted(p.rglob("*.dita")))
        elif p.suffix == ".dita" and p.exists():
            files.append(p)
        else:
            print(f"Skipping {p}: not a .dita file or directory", file=sys.stderr)
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--strict", action="store_true", help="treat open draft comments as errors")
    ap.add_argument("--format", choices=("text", "json"), default="text")
    args = ap.parse_args(argv)

    files = collect(args.paths)
    if not files:
        print("No .dita files found.", file=sys.stderr)
        return 1

    findings = [x for f in files for x in check_file(f, args.strict)]
    errors = sum(x.severity == "error" for x in findings)
    warnings = sum(x.severity == "warning" for x in findings)
    infos = sum(x.severity == "info" for x in findings)

    if args.format == "json":
        print(json.dumps({"files": len(files), "errors": errors, "warnings": warnings,
                          "info": infos, "findings": [asdict(x) for x in findings]}, indent=2))
    else:
        for x in findings:
            print(f"{x.severity.upper():8} {x.file}  [{x.rule}] {x.message}")
        status = "FAIL" if errors else "PASS"
        print(f"\n{status}: {len(files)} topic(s), {errors} error(s), {warnings} warning(s), {infos} open draft comment(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
