#!/usr/bin/env python3
"""Validate the Designwright v0.3 contract templates and governance docs.

Skill frontmatter (including unquoted colons) is validated as YAML by
validate_portable_plugin.py, so it is not re-checked here.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "templates/STACK.md",
    "templates/DESIGN.md",
    "templates/UX_SPEC.md",
    "docs/taste-ledger.md",
    "docs/maintenance-and-growth-plan.md",
]
STACK_STATUSES = {"Allowed", "Conditional", "Blocked"}
UX_REQUIRED_STATES = ["Empty", "Loading", "Warning", "Error", "Undo"]
URL_PATTERN = re.compile(r"https?://", re.IGNORECASE)
PLACEHOLDER_PATTERN = re.compile(r"^`?<[^>]+>`?$")


def _table_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            rows.append([cell.strip() for cell in stripped.strip("|").split("|")])
    return rows


def _section(text: str, heading_prefix: str) -> list[str] | None:
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(heading_prefix)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[start + 1 : end]


def _check_stack(text: str, errors: list[str]) -> None:
    eligibility = _section(text, "## 1. Environment & Compliance Eligibility")
    if eligibility is None:
        errors.append("templates/STACK.md is missing section: ## 1. Environment & Compliance Eligibility")
    else:
        rows = _table_rows(eligibility)
        if len(rows) < 3:
            errors.append("templates/STACK.md eligibility table has no runtime rows")
        else:
            header, data = rows[0], rows[2:]
            status_col = next((i for i, cell in enumerate(header) if cell.startswith("Status")), None)
            if status_col is None:
                errors.append("templates/STACK.md eligibility table has no Status column")
            else:
                for row in data:
                    value = row[status_col].strip("`") if status_col < len(row) else ""
                    if value not in STACK_STATUSES and not PLACEHOLDER_PATTERN.match(row[status_col] if status_col < len(row) else ""):
                        errors.append(
                            f"templates/STACK.md row {row[0]!r} has status {value!r}; "
                            "use Allowed, Conditional, Blocked, or a <placeholder>"
                        )
    decision = _section(text, "## 4. Decision Log")
    if decision is None:
        errors.append("templates/STACK.md is missing section: ## 4. Decision Log")
    else:
        body = "\n".join(decision)
        for label in ("**Chosen:**", "**Rejected:**"):
            if label not in body:
                errors.append(f"templates/STACK.md Decision Log is missing {label}")


def _check_design(text: str, errors: list[str]) -> None:
    if URL_PATTERN.search(text):
        errors.append("templates/DESIGN.md contains a URL; reference sources belong in the decision record")
    if "Blind origin check" not in text:
        errors.append("templates/DESIGN.md is missing the blind origin check line")
    for role in ("`display`", "`body`", "`data`"):
        if role not in text:
            errors.append(f"templates/DESIGN.md is missing type role {role}")


def _check_ux(text: str, errors: list[str]) -> None:
    for label in ("Critical Path", "Required States"):
        if label not in text:
            errors.append(f"templates/UX_SPEC.md is missing {label}")
    for state in UX_REQUIRED_STATES:
        if not re.search(rf"^\s*-\s+{state}\b", text, re.MULTILINE):
            errors.append(f"templates/UX_SPEC.md is missing required state: {state}")


def _check_ledger(text: str, errors: list[str]) -> None:
    rows = _table_rows(text.splitlines())
    expected = ["Date", "Project / Surface", "What Failed (UX / Visual / Runtime)", "Rule Added"]
    if not rows or rows[0] != expected:
        errors.append("docs/taste-ledger.md table header must be: " + " | ".join(expected))


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    checks = {
        "templates/STACK.md": _check_stack,
        "templates/DESIGN.md": _check_design,
        "templates/UX_SPEC.md": _check_ux,
        "docs/taste-ledger.md": _check_ledger,
    }
    for rel, func in checks.items():
        path = root / rel
        if path.is_file():
            func(path.read_text(encoding="utf-8"), errors)
    return errors


def main(repo_root: str | None = None) -> int:
    root = Path(repo_root) if repo_root else Path(__file__).resolve().parents[1]
    errors = check(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: v0.3 template and governance checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
