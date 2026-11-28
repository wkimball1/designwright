"""The validator must parse skill frontmatter as YAML.

The stated intent is that an unquoted colon in a skill description fails
validation. A line split on the first colon accepts that description.
"""

from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

import validate_portable_plugin as validator


ROOT = Path(__file__).resolve().parents[1]
SKILL = "designwright-data-density"
HISTORICAL_DESCRIPTION = (
    "Design or review data-dense UI: tables, dashboards, and screens where "
    "data is the interface. Covers density, empty/loading/error states, "
    "truncation, sorting and filtering, pagination, keyboard access, and "
    "chart annotation. Use for any screen dominated by data."
)
COMMITTED_DESCRIPTION = (
    "Design or review data-dense UI: tables, dashboards, and screens where "
    "data is the interface. Covers density, states, truncation, sorting and "
    "filtering, pagination, keyboard access, and chart annotation."
)


def _with_description(description_yaml: str) -> str:
    path = ROOT / "skills" / SKILL / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    lines = [
        description_yaml if line.startswith("description:") else line
        for line in text.splitlines()
    ]
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


class FrontmatterYamlTests(unittest.TestCase):
    def _copy(self, skill_text: str) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        (dest / "skills" / SKILL / "SKILL.md").write_text(skill_text, encoding="utf-8")
        return dest

    def test_unquoted_colon_description_fails_validation(self) -> None:
        root = self._copy(_with_description(f"description: {HISTORICAL_DESCRIPTION}"))
        self.assertEqual(
            validator.validate(root),
            [
                f"{SKILL}/SKILL.md: frontmatter is not valid YAML: "
                "mapping values are not allowed here"
            ],
        )

    def test_committed_quoted_description_parses_as_the_string(self) -> None:
        content = (ROOT / "skills" / SKILL / "SKILL.md").read_text(encoding="utf-8")
        mapping, errors = validator.read_skill_frontmatter(content, SKILL)
        self.assertEqual(errors, [])
        self.assertEqual(mapping["description"], COMMITTED_DESCRIPTION)

    def test_folded_historical_description_parses_as_the_string(self) -> None:
        content = _with_description(f"description: >-\n  {HISTORICAL_DESCRIPTION}")
        mapping, errors = validator.read_skill_frontmatter(content, SKILL)
        self.assertEqual(errors, [])
        self.assertEqual(mapping["description"], HISTORICAL_DESCRIPTION)

    def test_repository_skills_pass(self) -> None:
        self.assertEqual(validator.validate(ROOT), [])


if __name__ == "__main__":
    unittest.main()
