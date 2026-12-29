"""The validator must parse skill frontmatter as YAML.

The stated intent is that an unquoted colon in a skill description fails
validation. A line split on the first colon accepts that description.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import validate_portable_plugin as validator
import validate_theme as theme_validator
import validate_v03_additions as v03
import resolve_catalog_source as catalog_resolver
import save_theme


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


class V05AdditionsTests(unittest.TestCase):
    def _copy(self) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        return dest

    def test_repository_passes_v05_checks(self) -> None:
        self.assertEqual(v03.check(ROOT), [])

    def test_missing_invariants_fails(self) -> None:
        root = self._copy()
        (root / "rules" / "invariants.md").unlink()
        self.assertIn("Missing required file: rules/invariants.md", v03.check(root))

    def test_design_header_is_required(self) -> None:
        root = self._copy()
        path = root / "templates" / "DESIGN.md"
        path.write_text(path.read_text(encoding="utf-8").replace("Profile:", "Surface:", 1), encoding="utf-8")
        self.assertIn("templates/DESIGN.md is missing summary header line: Profile:", v03.check(root))

    def test_pattern_without_avoid_when_fails(self) -> None:
        root = self._copy()
        path = root / "patterns" / "patterns.json"
        payload = path.read_text(encoding="utf-8").replace('"avoid_when"', '"skip_when"', 1)
        path.write_text(payload, encoding="utf-8")
        errors = v03.check(root)
        self.assertTrue(any("missing avoid_when" in error for error in errors))

    def test_base_kits_pass_theme_validator(self) -> None:
        for kit_id in v03.REQUIRED_KITS:
            self.assertEqual(theme_validator.check_path(ROOT / "kits" / kit_id / "kit.json"), [])

    def test_low_contrast_theme_fails(self) -> None:
        theme = {
            "themeToggle": "icon",
            "color": {
                "light": {
                    "surface": "#ffffff",
                    "surface-raised": "#ffffff",
                    "surface-sunken": "#f4f4f4",
                    "line": "#777777",
                    "line-subtle": "#e6e6e6",
                    "ink": "#777777",
                    "ink-secondary": "#777777",
                    "ink-tertiary": "#777777",
                    "accent": "#777777",
                    "accent-ink": "#888888",
                    "accent_fill": "#777777",
                    "accent_text": "#777777",
                    "accent_wash": "#f4f4f4",
                    "on_accent": "#888888",
                    "success": "#777777",
                    "warning": "#777777",
                    "danger": "#777777",
                    "info": "#777777",
                },
                "dark": {
                    "surface": "#111111",
                    "surface-raised": "#1a1a1a",
                    "surface-sunken": "#0a0a0a",
                    "line": "#888888",
                    "line-subtle": "#2a2a2a",
                    "ink": "#eeeeee",
                    "ink-secondary": "#cccccc",
                    "ink-tertiary": "#aaaaaa",
                    "accent": "#7eb0ff",
                    "accent-ink": "#071018",
                    "accent_fill": "#7eb0ff",
                    "accent_text": "#7eb0ff",
                    "accent_wash": "#152033",
                    "on_accent": "#071018",
                    "success": "#5dcea0",
                    "warning": "#f0c14d",
                    "danger": "#ff8a80",
                    "info": "#7ec8ff",
                },
            },
            "type": {"roles": {"display": {"stack": "system-ui"}, "body": {"stack": "system-ui"}, "data": {"stack": "monospace"}}},
            "spacing": {"scale": [4, 8, 12, 16, 24]},
            "radius": {"control": 4, "card": 8},
        }
        errors = theme_validator.check_theme(theme, source="low-contrast")
        self.assertTrue(any("WCAG AA" in error for error in errors))

    def test_cream_serif_theme_fails(self) -> None:
        kit = (ROOT / "kits" / "warm-editorial" / "kit.json").read_text(encoding="utf-8")
        theme = __import__("json").loads(kit)
        theme["color"]["light"]["surface"] = "#f5f0e6"
        theme["type"]["roles"]["display"]["stack"] = "Georgia, serif"
        errors = theme_validator.check_theme(theme, source="cream-serif")
        self.assertTrue(any("cream/beige" in error for error in errors))

    def test_missing_line_subtle_fails(self) -> None:
        kit = __import__("json").loads((ROOT / "kits" / "crisp-utility" / "kit.json").read_text(encoding="utf-8"))
        del kit["color"]["light"]["line-subtle"]
        errors = theme_validator.check_theme(kit, source="missing-subtle")
        self.assertTrue(any("line-subtle" in error for error in errors))

    def test_heavy_line_subtle_fails(self) -> None:
        kit = __import__("json").loads((ROOT / "kits" / "crisp-utility" / "kit.json").read_text(encoding="utf-8"))
        kit["color"]["light"]["line-subtle"] = kit["color"]["light"]["line"]
        errors = theme_validator.check_theme(kit, source="heavy-subtle")
        self.assertTrue(any("line-subtle" in error for error in errors))

    def test_invisible_line_subtle_fails(self) -> None:
        kit = __import__("json").loads((ROOT / "kits" / "crisp-utility" / "kit.json").read_text(encoding="utf-8"))
        kit["color"]["light"]["line-subtle"] = kit["color"]["light"]["surface"]
        errors = theme_validator.check_theme(kit, source="invisible-subtle")
        self.assertTrue(any("line-subtle" in error for error in errors))

    def test_text_theme_toggle_fails(self) -> None:
        kit = __import__("json").loads((ROOT / "kits" / "crisp-utility" / "kit.json").read_text(encoding="utf-8"))
        kit["themeToggle"] = "text-button"
        errors = theme_validator.check_theme(kit, source="text-toggle")
        self.assertTrue(any("themeToggle" in error for error in errors))

    def test_save_theme_writes_validated_kit(self) -> None:
        root = self._copy()
        source = root / "kits" / "crisp-utility" / "kit.json"
        dest = save_theme.save_theme(source, "saved-utility", root / "kits")
        self.assertTrue((dest / "kit.json").is_file())
        self.assertTrue((dest / "tokens.css").is_file())
        self.assertEqual(theme_validator.check_path(dest / "kit.json"), [])

    def test_page_checks_are_default_and_optional_tests_remain(self) -> None:
        verify = (ROOT / "skills" / "designwright-verify-visual" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Run default script checks", verify)
        self.assertIn("Never run those two unasked", verify)
        optional = (ROOT / "skills" / "designwright-verify-visual" / "references" / "optional-tests.md").read_text(encoding="utf-8")
        self.assertIn("Script checks (default)", optional)
        self.assertIn("Hands-on test", optional)
        self.assertIn("Side by side", optional)
        self.assertIn("None of these run as a GitHub Action", optional)
        loop = (ROOT / "skills" / "designwright-ui-loop" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("do not stall", loop)
        self.assertIn("Base Kit", loop)
        self.assertIn("Creative Theme", loop)
        direction = (ROOT / "skills" / "designwright-direction" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Do not pause to ask the owner to pick from two or three visual directions", direction)
        self.assertIn("references/carbon-index-hook.md", direction)
        hook = (ROOT / "skills" / "designwright-direction" / "references" / "carbon-index-hook.md").read_text(encoding="utf-8")
        self.assertIn("DESIGN_LIBRARY_URL", hook)
        self.assertIn("AGENT_API_TOKEN", hook)
        self.assertIn("fall back to local `kits/` and `recipes/`", hook)
        page_checks = (ROOT / "skills" / "designwright-verify-visual" / "scripts" / "page-checks.js").read_text(encoding="utf-8")
        self.assertIn("prose wider than 90ch", page_checks)
        signal = __import__("json").loads((ROOT / "kits" / "signal-workbench" / "kit.json").read_text(encoding="utf-8"))
        self.assertEqual(signal["color"]["dark"]["surface"], "#0a0b0e")
        self.assertTrue(signal["type"]["roles"]["data"]["slashedZero"])
        self.assertIn("carbon_index_tokens", signal)

    def test_no_github_workflow_was_added(self) -> None:
        self.assertFalse((ROOT / ".github" / "workflows").exists())
        self.assertEqual(validator.validate(ROOT), [])


class ClientMarketplaceManifestTests(unittest.TestCase):
    def _copy(self) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        return dest

    def _write_json(self, root: Path, relative: str, payload: dict) -> None:
        path = root / relative
        path.write_text(__import__("json").dumps(payload, indent=2) + "\n", encoding="utf-8")

    def test_repository_client_manifests_pass(self) -> None:
        self.assertEqual(validator.validate(ROOT), [])
        for relative in (
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".github/plugin/marketplace.json",
            ".codex-plugin/plugin.json",
            ".agents/plugins/marketplace.json",
            ".cursor-plugin/plugin.json",
            ".cursor-plugin/marketplace.json",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_missing_cursor_marketplace_fails(self) -> None:
        root = self._copy()
        (root / ".cursor-plugin" / "marketplace.json").unlink()
        self.assertIn(".cursor-plugin/marketplace.json is missing", validator.validate(root))

    def test_plugin_manifest_version_mismatch_fails(self) -> None:
        root = self._copy()
        path = root / ".claude-plugin" / "plugin.json"
        payload = __import__("json").loads(path.read_text(encoding="utf-8"))
        payload["version"] = "0.0.0"
        self._write_json(root, ".claude-plugin/plugin.json", payload)
        self.assertIn(
            ".claude-plugin/plugin.json version '0.0.0' does not match plugin.json",
            validator.validate(root),
        )

    def test_parent_traversal_marketplace_source_fails(self) -> None:
        root = self._copy()
        path = root / ".github" / "plugin" / "marketplace.json"
        payload = __import__("json").loads(path.read_text(encoding="utf-8"))
        payload["plugins"][0]["source"] = "../designwright"
        self._write_json(root, ".github/plugin/marketplace.json", payload)
        self.assertIn(
            ".github/plugin/marketplace.json source '../designwright' must be '.' or './'",
            validator.validate(root),
        )

    def test_codex_marketplace_root_path_dot_slash_is_accepted(self) -> None:
        marketplace = __import__("json").loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(marketplace["plugins"][0]["source"], {"source": "local", "path": "./"})
        self.assertEqual(validator.validate(ROOT), [])

    def test_cursor_marketplace_rejects_plugin_entry_version(self) -> None:
        root = self._copy()
        path = root / ".cursor-plugin" / "marketplace.json"
        payload = __import__("json").loads(path.read_text(encoding="utf-8"))
        payload["plugins"][0]["version"] = "0.5.0"
        self._write_json(root, ".cursor-plugin/marketplace.json", payload)
        self.assertIn(
            ".cursor-plugin/marketplace.json plugin entry has unexpected fields: version",
            validator.validate(root),
        )

    def test_invalid_marketplace_json_fails(self) -> None:
        root = self._copy()
        (root / ".claude-plugin" / "marketplace.json").write_text("{", encoding="utf-8")
        errors = validator.validate(root)
        self.assertTrue(any(error.startswith(".claude-plugin/marketplace.json is not valid JSON:") for error in errors))


class CatalogTests(unittest.TestCase):
    def _copy(self) -> Path:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        dest = Path(temp) / "plugin"
        shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git"))
        return dest

    def test_repository_catalog_passes(self) -> None:
        self.assertEqual(v03.check(ROOT), [])

    def test_missing_catalog_fails(self) -> None:
        root = self._copy()
        (root / "catalog" / "catalog.json").unlink()
        self.assertIn("Missing required file: catalog/catalog.json", v03.check(root))

    def test_agpl_reuse_must_be_inspiration_only(self) -> None:
        root = self._copy()
        path = root / "catalog" / "catalog.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["apps"][0]["reuse"] = "reuse-with-attribution"
        path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        errors = v03.check(root)
        self.assertTrue(any("AGPL-3.0-only and must be inspiration-only" in error for error in errors))

    def test_archive_prefixes_are_rejected(self) -> None:
        root = self._copy()
        path = root / "catalog" / "catalog.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["apps"][0]["upstream_path"] = "source/src/spreadsheet"
        path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        errors = v03.check(root)
        self.assertTrue(any("real upstream path" in error for error in errors))

    def test_skills_mention_the_catalog(self) -> None:
        for skill in (
            "designwright-init",
            "designwright-direction",
            "designwright-component-intelligence",
            "designwright-ui-loop",
            "designwright-data-density",
            "designwright-independent-critique",
        ):
            text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("catalog/", text)

    def test_resolver_falls_back_to_public_links(self) -> None:
        env = os.environ.copy()
        env.pop("DESIGNWRIGHT_EVERYTHING_CHECKOUT", None)
        env.pop("DESIGNWRIGHT_BUILDER_CHECKOUT", None)
        with mock.patch.dict(os.environ, env, clear=True):
            with mock.patch.object(catalog_resolver, "LOCAL_SETTINGS_PATH", ROOT / "catalog" / "missing-local-checkouts.json"):
                catalog = catalog_resolver.load_catalog()
                app = catalog_resolver.find_app(catalog, "contracts")
                result = catalog_resolver.resolve_app(catalog, app, {})
        self.assertEqual(result["mode"], "public")
        self.assertIsNone(result["local_path"])
        self.assertIn("29453aee8ca22aa6128d7eb7a5e91353de000631", result["links"]["folder_pinned"])
        self.assertIn("/src/contracts", result["links"]["folder_current"])

    def test_resolver_uses_env_checkout_when_present(self) -> None:
        temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, temp)
        checkout = Path(temp) / "everything"
        (checkout / "src" / "contracts").mkdir(parents=True)
        with mock.patch.dict(os.environ, {"DESIGNWRIGHT_EVERYTHING_CHECKOUT": str(checkout)}, clear=False):
            catalog = catalog_resolver.load_catalog()
            app = catalog_resolver.find_app(catalog, "contracts")
            result = catalog_resolver.resolve_app(catalog, app, {})
        self.assertEqual(result["mode"], "local")
        self.assertTrue(result["local_path"].endswith("src/contracts"))
        self.assertEqual(result["configured_by"], "DESIGNWRIGHT_EVERYTHING_CHECKOUT")


if __name__ == "__main__":
    unittest.main()
