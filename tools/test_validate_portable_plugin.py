"""The validator must parse skill frontmatter as YAML.

The stated intent is that an unquoted colon in a skill description fails
validation. A line split on the first colon accepts that description.
"""

from __future__ import annotations

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import validate_portable_plugin as validator
import validate_v03_additions as v03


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


class PortableSkillRuleTests(unittest.TestCase):
    """Local stand-ins for the runtime doctor: Agent Skills portability rules."""

    def _copy(self) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        return dest

    def _skill_text(self) -> str:
        return (ROOT / "skills" / SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_uppercase_name_fails(self) -> None:
        content = self._skill_text().replace(f"name: {SKILL}", "name: Designwright-Data-Density", 1)
        _mapping, errors = validator.read_skill_frontmatter(content, "Designwright-Data-Density")
        self.assertEqual(
            errors,
            ["frontmatter name 'Designwright-Data-Density' must be 1-64 lowercase letters, digits, and single hyphens"],
        )

    def test_overlong_description_fails(self) -> None:
        content = _with_description(f"description: {'x' * 1025}")
        _mapping, errors = validator.read_skill_frontmatter(content, SKILL)
        self.assertEqual(errors, ["frontmatter description is 1025 characters; the limit is 1024"])

    def test_non_portable_key_fails(self) -> None:
        content = self._skill_text().replace("license: MIT", "license: MIT\nmodel: opus", 1)
        _mapping, errors = validator.read_skill_frontmatter(content, SKILL)
        self.assertEqual(errors, ["frontmatter has non-portable keys: model"])

    def test_broken_skill_link_fails(self) -> None:
        root = self._copy()
        (root / "skills" / "designwright-direction" / "references" / "comparative-reference-intake.md").unlink()
        self.assertEqual(
            validator.validate(root),
            [
                "skills/designwright-direction/SKILL.md: link "
                "'references/comparative-reference-intake.md' does not resolve",
                "skills/designwright-direction/references/divergent-redesign-mode.md: link "
                "'comparative-reference-intake.md' does not resolve",
            ],
        )

    def test_symlink_fails(self) -> None:
        root = self._copy()
        (root / "docs" / "linked.md").symlink_to(root / "README.md")
        self.assertEqual(validator.validate(root), ["unexpected symlink in package: docs/linked.md"])


class V03AdditionsTests(unittest.TestCase):
    def _copy(self) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        return dest

    def _run(self, root: Path) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = v03.main(str(root))
        return code, out.getvalue()

    def _edit(self, root: Path, rel: str, old: str, new: str) -> None:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_repository_passes_v03_checks(self) -> None:
        self.assertEqual(v03.check(ROOT), [])

    def test_missing_stack_template_fails(self) -> None:
        root = self._copy()
        (root / "templates" / "STACK.md").unlink()
        code, output = self._run(root)
        self.assertEqual(code, 1)
        self.assertEqual(output, "ERROR: Missing required file: templates/STACK.md\n")

    def test_missing_maintenance_plan_fails(self) -> None:
        root = self._copy()
        (root / "docs" / "maintenance-and-growth-plan.md").unlink()
        self.assertEqual(v03.check(root), ["Missing required file: docs/maintenance-and-growth-plan.md"])

    def test_stack_without_runtime_rows_fails(self) -> None:
        root = self._copy()
        path = root / "templates" / "STACK.md"
        kept = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("| `<runtime")]
        path.write_text("\n".join(kept) + "\n", encoding="utf-8")
        self.assertEqual(v03.check(root), ["templates/STACK.md eligibility table has no runtime rows"])

    def test_stack_invalid_status_fails(self) -> None:
        root = self._copy()
        self._edit(root, "templates/STACK.md", "| `<status>` |", "| Maybe |")
        self.assertEqual(
            v03.check(root),
            [
                "templates/STACK.md row '`<runtime, e.g. .NET / C#>`' has status 'Maybe'; "
                "use Allowed, Conditional, Blocked, or a <placeholder>"
            ],
        )

    def test_stack_without_decision_log_fails(self) -> None:
        root = self._copy()
        self._edit(root, "templates/STACK.md", "## 4. Decision Log", "## 4. Notes")
        self.assertEqual(v03.check(root), ["templates/STACK.md is missing section: ## 4. Decision Log"])

    def test_design_with_reference_url_fails(self) -> None:
        root = self._copy()
        self._edit(root, "templates/DESIGN.md", "`<ID>`", "https://example.com/ref")
        self.assertEqual(
            v03.check(root),
            ["templates/DESIGN.md contains a URL; reference sources belong in the decision record"],
        )

    def test_ux_spec_missing_state_fails(self) -> None:
        root = self._copy()
        self._edit(root, "templates/UX_SPEC.md", "  - Undo / Revert", "  - Revert")
        self.assertEqual(v03.check(root), ["templates/UX_SPEC.md is missing required state: Undo"])


class DivergentRedesignModeTests(unittest.TestCase):
    """The optional big-redesign mode lives inside an existing skill, not as an eleventh one."""

    MODE = ROOT / "skills" / "designwright-direction" / "references" / "divergent-redesign-mode.md"

    def test_mode_is_a_direction_reference_not_a_skill(self) -> None:
        self.assertTrue(self.MODE.is_file())
        self.assertEqual(list((ROOT / "skills" / "designwright-direction" / "references").rglob("SKILL.md")), [])

    def test_skills_point_to_the_mode(self) -> None:
        direction = (ROOT / "skills" / "designwright-direction" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("](references/divergent-redesign-mode.md)", direction)
        self.assertIn("never start it unasked", direction)
        loop = (ROOT / "skills" / "designwright-ui-loop" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Optional modes", loop)
        self.assertIn("never starts unasked", loop)
        self.assertIn("once per piece of work", loop)
        self.assertIn("`.design/decisions.md`", loop)
        critique = (ROOT / "skills" / "designwright-independent-critique" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("divergent redesign mode", critique)

    def test_mode_keeps_its_required_parts(self) -> None:
        text = self.MODE.read_text(encoding="utf-8")
        for part in (
            "It never starts unasked",
            "## When to offer it",
            "Offer it once per piece of work",
            "do not offer it again unless the owner raises it",
            "Cost:",
            "Gain:",
            "one project",
            "different models",
            "never by the other designer",
            "Label the directions 1 and 2 at random",
            "never real user or client records",
            "dark and light",
            "every prompt given to each role",
            "turned-down lists with reasons",
            "the final values",
            "**On a yes,**",
            "**On a no,**",
            "Do not offer it for",
            "**Evidence so far:**",
            "**Single-model fallback:**",
            "**Share one fixture set.**",
            "**Draw pictures before code.**",
            "**Give each color one meaning.**",
            "**Cross-critique once.**",
            "**Revise once.**",
            "**Decide blind.**",
            "question that structure and the flow",
            "## Kept record",
        ):
            self.assertIn(part, text)


if __name__ == "__main__":
    unittest.main()
