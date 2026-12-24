#!/usr/bin/env python3
"""Validate the skills-first Designwright portable Agent Plugin."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    yaml = None


SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
EXPECTED_MANIFEST = {
    "$schema": SCHEMA_URL,
    "name": "designwright",
    "version": "0.5.0",
    "description": "Evidence-first, project-adaptive design and video-direction workflow skills for agent clients.",
    "author": {"name": "wkimball1"},
    "repository": "https://github.com/wkimball1/designwright",
    "keywords": ["design", "design-systems", "evidence", "ux", "video", "agent-skills"],
}
REQUIRED_SKILLS = {
    "designwright-init",
    "designwright-direction",
    "designwright-component-intelligence",
    "designwright-data-density",
    "designwright-evidence-loop",
    "designwright-independent-critique",
    "designwright-ui-loop",
    "designwright-verify-visual",
    "designwright-video-direction",
    "designwright-video-critique",
}
PLUGIN_NAME_PATTERN = re.compile(r"^[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$")
FRONTMATTER_KEY_PATTERN = re.compile(r"^[A-Za-z0-9_-]+$")
# Agent Skills portability rules, checked locally instead of relying on a runtime doctor.
SKILL_NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKILL_NAME_MAX = 64
SKILL_DESCRIPTION_MAX = 1024
SKILL_COMPATIBILITY_MAX = 500
SKILL_FRONTMATTER_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MARKDOWN_LINK_PATTERN = re.compile(r"\]\(([^)\s]+)\)")
ROOT_PLUGIN_SOURCES = {".", "./"}
CLIENT_PLUGIN_MANIFESTS = (
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
)
STRING_SOURCE_MARKETPLACES = (
    ".claude-plugin/marketplace.json",
    ".github/plugin/marketplace.json",
    ".cursor-plugin/marketplace.json",
)
CODEX_MARKETPLACE = ".agents/plugins/marketplace.json"
CURSOR_MARKETPLACE_ENTRY_KEYS = {"name", "source", "description", "minClientVersions"}
CURSOR_PLUGIN_KEYS = {
    "name",
    "displayName",
    "description",
    "version",
    "minClientVersions",
    "author",
    "publisher",
    "homepage",
    "repository",
    "license",
    "logo",
    "keywords",
    "category",
    "tags",
    "commands",
    "agents",
    "skills",
    "rules",
    "hooks",
    "variables",
    "mcpServers",
}


class DuplicateKeyError(ValueError):
    """Raised when JSON contains a duplicate object key."""


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _read_json_object(root: Path, relative: str, errors: list[str]) -> dict[str, Any] | None:
    path = root / relative
    if not path.is_file():
        errors.append(f"{relative} is missing")
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_pairs)
    except (OSError, UnicodeError, json.JSONDecodeError, DuplicateKeyError) as exc:
        errors.append(f"{relative} is not valid JSON: {exc}")
        return None
    if not isinstance(value, dict):
        errors.append(f"{relative} must contain a JSON object")
        return None
    return value


def _read_manifest(root: Path, errors: list[str]) -> dict[str, Any] | None:
    return _read_json_object(root, "plugin.json", errors)


def _check_manifest(manifest: dict[str, Any], errors: list[str]) -> None:
    expected_keys = set(EXPECTED_MANIFEST)
    actual_keys = set(manifest)
    if actual_keys != expected_keys:
        missing = sorted(expected_keys - actual_keys)
        unexpected = sorted(actual_keys - expected_keys)
        if missing:
            errors.append(f"plugin.json is missing fields: {', '.join(missing)}")
        if unexpected:
            errors.append(f"plugin.json has unexpected fields: {', '.join(unexpected)}")
    if manifest != EXPECTED_MANIFEST:
        errors.append("plugin.json fields or values do not match the Designwright 0.5.0 contract")

    name = manifest.get("name")
    if isinstance(name, str):
        if len(name) > 64 or "--" in name or ".." in name or not PLUGIN_NAME_PATTERN.fullmatch(name):
            errors.append(f"plugin name is invalid: {name!r}")


class RepeatedYamlKey(ValueError):
    def __init__(self, key: object) -> None:
        self.key = key
        super().__init__(key)


class _UniqueKeyLoader(yaml.SafeLoader if yaml is not None else object):
    pass


def _construct_unique_mapping(loader: yaml.SafeLoader, node: yaml.Node, deep: bool = False) -> dict[Any, Any]:
    # PyYAML keeps the last duplicate key. A repeated name or description must fail.
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise RepeatedYamlKey(key)
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


if yaml is not None:
    _UniqueKeyLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        _construct_unique_mapping,
    )


def _frontmatter_block(content: str) -> tuple[str | None, list[str]]:
    lines = content.splitlines()
    if not lines or lines[0] != "---" or not content.startswith("---"):
        return None, ["frontmatter must start with --- at byte 0"]
    closing_index = next((index for index in range(1, len(lines)) if lines[index] == "---"), None)
    if closing_index is None:
        return None, ["frontmatter is missing its closing ---"]
    errors: list[str] = []
    if not any(line.strip() for line in lines[closing_index + 1 :]):
        errors.append("skill body is empty")
    return "\n".join(lines[1:closing_index]) + "\n", errors


def _string_field(fields: dict[Any, Any], key: str, errors: list[str]) -> str | None:
    if key not in fields or fields[key] is None:
        errors.append(f"frontmatter {key} is missing")
        return None
    value = fields[key]
    if not isinstance(value, str):
        errors.append(f"frontmatter {key} must be a string")
        return None
    if not value.strip():
        errors.append(f"frontmatter {key} is missing")
        return None
    return value


def read_skill_frontmatter(content: str, expected_name: str) -> tuple[dict[str, Any] | None, list[str]]:
    block, errors = _frontmatter_block(content)
    if block is None:
        return None, errors
    if yaml is None:
        errors.append("PyYAML is required to parse skill frontmatter")
        return None, errors
    try:
        loaded = yaml.load(block, Loader=_UniqueKeyLoader)
    except RepeatedYamlKey as exc:
        errors.append(f"frontmatter repeats key {exc.key!r}")
        return None, errors
    except yaml.YAMLError as exc:
        detail = str(exc).splitlines()[0].strip()
        errors.append(f"frontmatter is not valid YAML: {detail}")
        return None, errors
    if not isinstance(loaded, dict):
        errors.append("frontmatter must be a YAML mapping")
        return None, errors

    for key in loaded:
        if not isinstance(key, str) or not FRONTMATTER_KEY_PATTERN.fullmatch(key):
            errors.append(f"frontmatter key {key!r} is invalid")
    unknown = sorted(str(key) for key in loaded if key not in SKILL_FRONTMATTER_KEYS)
    if unknown:
        errors.append(f"frontmatter has non-portable keys: {', '.join(unknown)}")
    name = _string_field(loaded, "name", errors)
    if name is not None:
        if name != expected_name:
            errors.append(f"frontmatter name {name!r} does not match directory {expected_name!r}")
        if len(name) > SKILL_NAME_MAX or not SKILL_NAME_PATTERN.fullmatch(name):
            errors.append(f"frontmatter name {name!r} must be 1-{SKILL_NAME_MAX} lowercase letters, digits, and single hyphens")
    description = _string_field(loaded, "description", errors)
    if description is not None and len(description) > SKILL_DESCRIPTION_MAX:
        errors.append(f"frontmatter description is {len(description)} characters; the limit is {SKILL_DESCRIPTION_MAX}")
    if "compatibility" in loaded:
        compatibility = loaded["compatibility"]
        if not isinstance(compatibility, str) or len(compatibility) > SKILL_COMPATIBILITY_MAX:
            errors.append(f"frontmatter compatibility must be a string of at most {SKILL_COMPATIBILITY_MAX} characters")
    if "metadata" in loaded and not isinstance(loaded["metadata"], dict):
        errors.append("frontmatter metadata must be a mapping")
    return loaded, errors


def _parse_frontmatter(content: str, expected_name: str) -> list[str]:
    _mapping, errors = read_skill_frontmatter(content, expected_name)
    return errors


def _check_skills(root: Path, errors: list[str]) -> None:
    skills_root = root / "skills"
    if not skills_root.is_dir():
        errors.append("skills/ is missing")
        return

    actual_skills = {entry.name for entry in skills_root.iterdir() if entry.is_dir()}
    if actual_skills != REQUIRED_SKILLS:
        missing = sorted(REQUIRED_SKILLS - actual_skills)
        unexpected = sorted(actual_skills - REQUIRED_SKILLS)
        if missing:
            errors.append(f"skills/ is missing: {', '.join(missing)}")
        if unexpected:
            errors.append(f"skills/ has unexpected immediate directories: {', '.join(unexpected)}")

    for skill_name in sorted(REQUIRED_SKILLS):
        skill_path = skills_root / skill_name / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"{skill_name}/SKILL.md is missing")
            continue
        try:
            content = skill_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{skill_name}/SKILL.md cannot be read: {exc}")
            continue
        for message in _parse_frontmatter(content, skill_name):
            errors.append(f"{skill_name}/SKILL.md: {message}")


def _check_skill_links(root: Path, errors: list[str]) -> None:
    # Relative links in a skill must resolve inside that skill's own directory.
    for skill_name in sorted(REQUIRED_SKILLS):
        skill_dir = root / "skills" / skill_name
        for doc in sorted(skill_dir.rglob("*.md")) if skill_dir.is_dir() else []:
            try:
                text = doc.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            for target in MARKDOWN_LINK_PATTERN.findall(text):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                path = target.split("#", 1)[0]
                resolved = (doc.parent / path).resolve()
                rel_doc = doc.relative_to(root).as_posix()
                if not resolved.is_relative_to(skill_dir.resolve()):
                    errors.append(f"{rel_doc}: link {target!r} leaves the skill directory")
                elif not resolved.exists():
                    errors.append(f"{rel_doc}: link {target!r} does not resolve")


def _check_no_symlinks(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*")):
        if ".git" in path.relative_to(root).parts:
            continue
        if path.is_symlink():
            errors.append(f"unexpected symlink in package: {path.relative_to(root).as_posix()}")


def _check_forbidden_content(root: Path, errors: list[str]) -> None:
    for filename in ("mcp.json", "plugin.yaml", "plugin.yml"):
        if (root / filename).exists():
            errors.append(f"unexpected {filename} at plugin root")
    workflows = root / ".github" / "workflows"
    if workflows.exists():
        errors.append("unexpected .github/workflows/ content")


def _identity_fields(manifest: dict[str, Any]) -> tuple[str, str, str]:
    return (
        str(manifest.get("name", "")),
        str(manifest.get("version", "")),
        str(manifest.get("description", "")),
    )


def _check_identity(relative: str, payload: dict[str, Any], errors: list[str]) -> None:
    expected_name, expected_version, expected_description = _identity_fields(EXPECTED_MANIFEST)
    if payload.get("name") != expected_name:
        errors.append(f"{relative} name {payload.get('name')!r} does not match plugin.json")
    if payload.get("version") != expected_version:
        errors.append(f"{relative} version {payload.get('version')!r} does not match plugin.json")
    if payload.get("description") != expected_description:
        errors.append(f"{relative} description does not match plugin.json")


def _resolve_root_source(root: Path, relative: str, source: object, errors: list[str]) -> None:
    if not isinstance(source, str) or source not in ROOT_PLUGIN_SOURCES:
        errors.append(f"{relative} source {source!r} must be '.' or './'")
        return
    resolved = (root / source).resolve()
    if resolved != root.resolve():
        errors.append(f"{relative} source {source!r} does not resolve to the repository root")
        return
    if ".." in Path(source).parts:
        errors.append(f"{relative} source {source!r} must not traverse parent directories")


def _marketplace_plugin_entry(relative: str, marketplace: dict[str, Any], errors: list[str]) -> dict[str, Any] | None:
    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or len(plugins) != 1 or not isinstance(plugins[0], dict):
        errors.append(f"{relative} must list exactly one designwright plugin")
        return None
    entry = plugins[0]
    if entry.get("name") != EXPECTED_MANIFEST["name"]:
        errors.append(f"{relative} plugin name {entry.get('name')!r} does not match plugin.json")
    return entry


def _check_client_plugin_manifests(root: Path, errors: list[str]) -> None:
    for relative in CLIENT_PLUGIN_MANIFESTS:
        payload = _read_json_object(root, relative, errors)
        if payload is None:
            continue
        _check_identity(relative, payload, errors)
        if relative == ".cursor-plugin/plugin.json":
            unexpected = sorted(set(payload) - CURSOR_PLUGIN_KEYS)
            if unexpected:
                errors.append(f"{relative} has unexpected fields: {', '.join(unexpected)}")
            author = payload.get("author")
            if not isinstance(author, dict) or author.get("name") != EXPECTED_MANIFEST["author"]["name"]:
                errors.append(f"{relative} author.name must match plugin.json")
        if relative == ".codex-plugin/plugin.json":
            skills = payload.get("skills")
            if skills != "./skills/":
                errors.append(f"{relative} skills path must be './skills/'")
            elif not (root / "skills").is_dir():
                errors.append(f"{relative} skills path './skills/' does not resolve")


def _check_string_source_marketplace(root: Path, relative: str, errors: list[str]) -> None:
    marketplace = _read_json_object(root, relative, errors)
    if marketplace is None:
        return
    if marketplace.get("name") != EXPECTED_MANIFEST["name"]:
        errors.append(f"{relative} marketplace name {marketplace.get('name')!r} does not match plugin.json")
    owner = marketplace.get("owner")
    if not isinstance(owner, dict) or owner.get("name") != EXPECTED_MANIFEST["author"]["name"]:
        errors.append(f"{relative} owner.name must be {EXPECTED_MANIFEST['author']['name']!r}")
    if relative in {".github/plugin/marketplace.json", ".cursor-plugin/marketplace.json"}:
        metadata = marketplace.get("metadata")
        if not isinstance(metadata, dict):
            errors.append(f"{relative} metadata is missing")
        else:
            if metadata.get("description") != EXPECTED_MANIFEST["description"]:
                errors.append(f"{relative} metadata.description does not match plugin.json")
            if metadata.get("version") != EXPECTED_MANIFEST["version"]:
                errors.append(f"{relative} metadata.version does not match plugin.json")
    if relative == ".claude-plugin/marketplace.json":
        if marketplace.get("description") != EXPECTED_MANIFEST["description"]:
            errors.append(f"{relative} description does not match plugin.json")
        if marketplace.get("version") != EXPECTED_MANIFEST["version"]:
            errors.append(f"{relative} version does not match plugin.json")
    entry = _marketplace_plugin_entry(relative, marketplace, errors)
    if entry is None:
        return
    if relative == ".cursor-plugin/marketplace.json":
        unexpected = sorted(set(entry) - CURSOR_MARKETPLACE_ENTRY_KEYS)
        if unexpected:
            errors.append(f"{relative} plugin entry has unexpected fields: {', '.join(unexpected)}")
    if "description" in entry and entry.get("description") != EXPECTED_MANIFEST["description"]:
        errors.append(f"{relative} plugin description does not match plugin.json")
    if "version" in entry and entry.get("version") != EXPECTED_MANIFEST["version"]:
        errors.append(f"{relative} plugin version does not match plugin.json")
    _resolve_root_source(root, relative, entry.get("source"), errors)


def _check_codex_marketplace(root: Path, errors: list[str]) -> None:
    relative = CODEX_MARKETPLACE
    marketplace = _read_json_object(root, relative, errors)
    if marketplace is None:
        return
    if marketplace.get("name") != EXPECTED_MANIFEST["name"]:
        errors.append(f"{relative} marketplace name {marketplace.get('name')!r} does not match plugin.json")
    interface = marketplace.get("interface")
    if not isinstance(interface, dict) or interface.get("displayName") != "Designwright":
        errors.append(f"{relative} interface.displayName must be 'Designwright'")
    entry = _marketplace_plugin_entry(relative, marketplace, errors)
    if entry is None:
        return
    source = entry.get("source")
    if not isinstance(source, dict) or source.get("source") != "local":
        errors.append(f"{relative} plugin source must be a local path object")
        return
    _resolve_root_source(root, relative, source.get("path"), errors)
    policy = entry.get("policy")
    if not isinstance(policy, dict):
        errors.append(f"{relative} plugin policy is missing")
    else:
        if policy.get("installation") != "AVAILABLE":
            errors.append(f"{relative} policy.installation must be 'AVAILABLE'")
        if policy.get("authentication") != "ON_INSTALL":
            errors.append(f"{relative} policy.authentication must be 'ON_INSTALL'")
    if not isinstance(entry.get("category"), str) or not str(entry.get("category")).strip():
        errors.append(f"{relative} plugin category is missing")


def _check_client_manifests(root: Path, errors: list[str]) -> None:
    _check_client_plugin_manifests(root, errors)
    for relative in STRING_SOURCE_MARKETPLACES:
        _check_string_source_marketplace(root, relative, errors)
    _check_codex_marketplace(root, errors)


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    manifest = _read_manifest(root, errors)
    if manifest is not None:
        _check_manifest(manifest, errors)
    _check_skills(root, errors)
    _check_skill_links(root, errors)
    _check_no_symlinks(root, errors)
    _check_forbidden_content(root, errors)
    _check_client_manifests(root, errors)
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Portable plugin validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print("PASS: plugin.json manifest matches the Designwright 0.5.0 contract")
    print("PASS: ten required Agent Skills have YAML frontmatter and matching names")
    print("PASS: skill frontmatter keys, name format, and length limits are portable; skill links resolve; no symlinks")
    print("PASS: no MCP, native Hermes, or GitHub workflow content is present")
    print("PASS: Claude, Copilot, Codex, and Cursor plugin and marketplace manifests match plugin.json")
    print("Portable plugin validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
