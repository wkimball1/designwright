#!/usr/bin/env python3
"""Resolve catalog app source to a local checkout or the public upstream links.

Precedence for each upstream:
1. DESIGNWRIGHT_EVERYTHING_CHECKOUT or DESIGNWRIGHT_BUILDER_CHECKOUT
2. catalog/local-checkouts.json
3. public pinned and current links

The resolver never hardcodes a private repository name. A missing local path
falls back to the public links.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "catalog" / "catalog.json"
LOCAL_SETTINGS_PATH = ROOT / "catalog" / "local-checkouts.json"


def load_catalog() -> dict[str, Any]:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def load_local_settings() -> dict[str, str]:
    if not LOCAL_SETTINGS_PATH.is_file():
        return {}
    payload = json.loads(LOCAL_SETTINGS_PATH.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit("catalog/local-checkouts.json must contain a JSON object")
    settings: dict[str, str] = {}
    for key in ("everything", "builder"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            settings[key] = value.strip()
    return settings


def configured_checkout(source_id: str, source: dict[str, Any], settings: dict[str, str]) -> tuple[str | None, str | None]:
    env_name = source["checkout_env"]
    env_value = os.environ.get(env_name, "").strip()
    if env_value:
        return env_value, env_name
    setting_key = source["checkout_setting"]
    if setting_key in settings:
        return settings[setting_key], "catalog/local-checkouts.json"
    return None, None


def local_app_path(checkout: str, upstream_path: str) -> Path:
    root = Path(checkout).expanduser()
    if upstream_path in {".", ""}:
        return root
    return root / upstream_path


def resolve_app(catalog: dict[str, Any], app: dict[str, Any], settings: dict[str, str]) -> dict[str, Any]:
    source = catalog["sources"][app["source"]]
    checkout, configured_by = configured_checkout(app["source"], source, settings)
    result: dict[str, Any] = {
        "id": app["id"],
        "name": app["name"],
        "license": app["license"],
        "reuse": app["reuse"],
        "source": app["source"],
        "upstream_path": app["upstream_path"],
        "commit": source["commit"],
        "links": app["links"],
        "mode": "public",
        "local_path": None,
        "configured_by": configured_by,
        "fallback_reason": None,
    }
    if not checkout:
        result["fallback_reason"] = "no local checkout configured"
        return result
    path = local_app_path(checkout, app["upstream_path"])
    if path.is_dir():
        result["mode"] = "local"
        result["local_path"] = str(path.resolve())
        return result
    result["fallback_reason"] = f"configured checkout path is missing: {path}"
    return result


def find_app(catalog: dict[str, Any], app_id: str) -> dict[str, Any]:
    for app in catalog["apps"]:
        if app["id"] == app_id or app["name"].lower() == app_id.lower():
            return app
    known = ", ".join(app["id"] for app in catalog["apps"])
    raise SystemExit(f"unknown app {app_id!r}. Known ids: {known}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", nargs="?", help="Catalog app id, for example contracts")
    parser.add_argument("--list", action="store_true", help="Resolve every catalog app")
    args = parser.parse_args(argv)

    catalog = load_catalog()
    settings = load_local_settings()

    if args.list:
        payload = [resolve_app(catalog, app, settings) for app in catalog["apps"]]
        json.dump(payload, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if not args.app:
        parser.error("provide an app id or --list")
    app = find_app(catalog, args.app)
    json.dump(resolve_app(catalog, app, settings), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
