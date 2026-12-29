"""Command-line interface for validation and packaging."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .bundle import build_archives
from .validation import validate_skill


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt-partner",
        description="Validate and package the PromptPartner Agent Skill.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    for command in ("validate", "build"):
        subcommand = subcommands.add_parser(command)
        subcommand.add_argument(
            "--skill-dir",
            type=Path,
            default=Path("prompt-partner"),
            help="Path to the directory containing SKILL.md (default: prompt-partner)",
        )
        if command == "build":
            subcommand.add_argument(
                "--output-dir",
                type=Path,
                default=Path("dist"),
                help="Archive output directory (default: dist)",
            )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    skill_dir = args.skill_dir.resolve()

    try:
        if args.command == "validate":
            report = validate_skill(skill_dir)
            for warning in report.warnings:
                print(f"WARN: {warning}")
            for error in report.errors:
                print(f"ERROR: {error}", file=sys.stderr)
            if not report.ok:
                return 1
            print(f"PASS: {skill_dir} is valid")
            return 0

        result = build_archives(skill_dir, args.output_dir.resolve())
        print(f"PASS: validated {skill_dir}")
        for archive in result.archives:
            print(f"BUILD: {archive}")
            print(f"SHA256: {result.checksums[archive.name]}")
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
