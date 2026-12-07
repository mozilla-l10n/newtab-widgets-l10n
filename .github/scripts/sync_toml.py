#!/usr/bin/env python3
"""
Merge two l10n.toml files: everything (basepath, [[paths]], per-path locale
lists) comes from the framed-widgets file, while the top-level `locales` list
comes from this repository's file.

Import (framed-widgets -> here):
    sync_toml.py upstream/locales/l10n.toml l10n.toml
Export (here -> framed-widgets):
    sync_toml.py upstream/locales/l10n.toml l10n.toml upstream/locales/l10n.toml
"""

import argparse
import sys

import tomlkit


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("paths_toml", help="TOML file to take paths from")
    parser.add_argument("locales_toml", help="TOML file to take the locales list from")
    parser.add_argument(
        "output", nargs="?", help="File to write (default: LOCALES_TOML)"
    )
    args = parser.parse_args()
    output = args.output or args.locales_toml

    with open(args.paths_toml, encoding="utf-8") as f:
        result = tomlkit.load(f)
    with open(args.locales_toml, encoding="utf-8") as f:
        locales = tomlkit.load(f)

    if "locales" not in locales:
        sys.exit(f"No top-level locales list found in {args.locales_toml}")
    result["locales"] = locales["locales"]

    with open(output, "w", encoding="utf-8") as f:
        tomlkit.dump(result, f)


if __name__ == "__main__":
    main()
