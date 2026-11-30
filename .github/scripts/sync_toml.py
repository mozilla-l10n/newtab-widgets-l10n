#!/usr/bin/env python3
"""
Copy the upstream l10n.toml over the local one, keeping the local top-level
`locales` list. Everything else (basepath, [[paths]], per-path locale lists)
comes from upstream.

Usage: sync_toml.py UPSTREAM_TOML LOCAL_TOML
"""

import sys

import tomlkit


def main():
    upstream_path, local_path = sys.argv[1], sys.argv[2]
    with open(upstream_path, encoding="utf-8") as f:
        upstream = tomlkit.load(f)
    with open(local_path, encoding="utf-8") as f:
        local = tomlkit.load(f)

    if "locales" not in local:
        sys.exit(f"No top-level locales list found in {local_path}")
    upstream["locales"] = local["locales"]

    with open(local_path, "w", encoding="utf-8") as f:
        tomlkit.dump(upstream, f)


if __name__ == "__main__":
    main()
