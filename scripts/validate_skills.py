#!/usr/bin/env python3
"""Validate every skill under skills/: front matter, size and internal links.

Checks for each skills/<name>/SKILL.md:
- YAML front matter with `name` and `description`
- name is kebab-case and matches the folder name
- description is 1024 characters or fewer and has no angle brackets
- SKILL.md body is under 500 lines
- every file path mentioned in backticks (references/, assets/, scripts/,
  examples/) exists in the skill folder

Usage: python3 scripts/validate_skills.py [skills-dir]
Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATH_RE = re.compile(r"`((?:references|assets|scripts|examples)/[^`\s<>]+)`")


def front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML front matter (---).")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("Front matter is not closed with ---.")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, text[end + 4:]


def check_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill_dir.name}: missing SKILL.md"]
    try:
        fields, body = front_matter(skill_md.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not name:
        errors.append(f"{skill_dir.name}: front matter has no name.")
    elif not NAME_RE.match(name):
        errors.append(f"{skill_dir.name}: name '{name}' must be kebab-case.")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name '{name}' doesn't match the folder name.")
    if not desc:
        errors.append(f"{skill_dir.name}: front matter has no description.")
    elif len(desc) > 1024:
        errors.append(f"{skill_dir.name}: description is {len(desc)} characters; the limit is 1024.")
    if "<" in desc or ">" in desc:
        errors.append(f"{skill_dir.name}: description must not contain angle brackets.")

    lines = body.count("\n")
    if lines >= 500:
        errors.append(f"{skill_dir.name}: SKILL.md body is {lines} lines; keep it under 500.")

    for md in [skill_md, *skill_dir.glob("references/*.md")]:
        for ref in sorted(set(PATH_RE.findall(md.read_text(encoding="utf-8")))):
            if not (skill_dir / ref.rstrip("/")).exists():
                errors.append(f"{skill_dir.name}: {md.name} mentions '{ref}', which doesn't exist.")
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    skills = sorted(p for p in root.iterdir() if p.is_dir())
    if not skills:
        print(f"No skills found in {root}.")
        return 1
    errors = [e for s in skills for e in check_skill(s)]
    for e in errors:
        print(f"ERROR    {e}")
    print(f"\n{'FAIL' if errors else 'PASS'}: {len(skills)} skill(s), {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
