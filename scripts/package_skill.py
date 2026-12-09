#!/usr/bin/env python3
"""Build a Claude chat-compatible ZIP from the shared Prompt Refiner skill."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".claude" / "skills" / "prompt-refiner"
ZIP_ROOT = "prompt-refiner"
STANDARD_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CLAUDE_CODE_ONLY_KEYS = {"user-invocable", "disable-model-invocation"}


def make_chat_compatible_skill(source: str) -> str:
    """Keep Agent Skills standard fields and remove Claude Code-only controls."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?", source, flags=re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must begin with a closed YAML frontmatter block.")

    kept_lines: list[str] = []
    current_key: str | None = None
    for line in match.group(1).splitlines():
        if not line.strip():
            kept_lines.append(line)
            continue
        key_match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):(?:\s|$)", line)
        if key_match:
            current_key = key_match.group(1)
            if current_key in CLAUDE_CODE_ONLY_KEYS:
                continue
            if current_key not in STANDARD_KEYS:
                raise ValueError(
                    f"Unsupported frontmatter key for Claude chat packaging: {current_key!r}."
                )
            if current_key == "allowed-tools":
                raise ValueError("Do not package allowed-tools; this skill must not pre-authorize tools.")
            kept_lines.append(line)
            continue
        if line[:1].isspace():
            if current_key in CLAUDE_CODE_ONLY_KEYS:
                continue
            if current_key is None:
                raise ValueError("Unexpected indented frontmatter line without a parent key.")
            kept_lines.append(line)
            continue
        if line.lstrip().startswith("#"):
            kept_lines.append(line)
            continue
        raise ValueError(f"Unrecognized YAML frontmatter line: {line!r}")

    standard_frontmatter = "\n".join(kept_lines).strip()
    required = {"name", "description", "compatibility"}
    present = {
        key
        for key in required
        if re.search(rf"(?m)^{re.escape(key)}:\s*.+$", standard_frontmatter)
    }
    missing = required - present
    if missing:
        raise ValueError("Missing standard Agent Skills field(s): " + ", ".join(sorted(missing)))

    description_match = re.search(r"(?m)^description:\s*(.+)$", standard_frontmatter)
    compatibility_match = re.search(r"(?m)^compatibility:\s*(.+)$", standard_frontmatter)
    if not description_match or len(description_match.group(1)) > 1024:
        raise ValueError("Agent Skills description must be present and no longer than 1024 characters.")
    if not compatibility_match or len(compatibility_match.group(1)) > 500:
        raise ValueError("Agent Skills compatibility must be present and no longer than 500 characters.")

    body = source[match.end():]
    return f"---\n{standard_frontmatter}\n---\n\n{body.lstrip()}"


def iter_skill_files() -> Iterable[Path]:
    if not SKILL_DIR.is_dir():
        raise FileNotFoundError(f"Skill folder not found: {SKILL_DIR}")
    files = sorted(SKILL_DIR.rglob("*"))
    markdown_files = []
    for path in files:
        if path.is_symlink():
            raise ValueError(f"Symbolic links are not allowed in a distributable skill: {path}")
        if path.is_dir():
            continue
        if path.suffix.lower() != ".md":
            raise ValueError(f"Only Markdown files may be included in the Claude chat package: {path}")
        markdown_files.append(path)
    if not markdown_files or not (SKILL_DIR / "SKILL.md").is_file():
        raise ValueError("The skill package must contain SKILL.md.")
    return markdown_files


def build_package(output: Path) -> int:
    output = output if output.is_absolute() else ROOT / output
    output = output.resolve()
    if output.is_relative_to(SKILL_DIR.resolve()):
        raise ValueError("Output ZIP must not be written inside the source skill directory.")

    files = list(iter_skill_files())
    output.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(SKILL_DIR)
            archive_name = f"{ZIP_ROOT}/{relative.as_posix()}"
            data = (
                make_chat_compatible_skill(path.read_text(encoding="utf-8")).encode("utf-8")
                if relative.as_posix() == "SKILL.md"
                else path.read_bytes()
            )
            info = zipfile.ZipInfo(archive_name, date_time=(2024, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)

    with zipfile.ZipFile(output, "r") as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"ZIP validation failed at {bad_member}.")
        names = set(archive.namelist())
        expected = {
            f"{ZIP_ROOT}/SKILL.md",
            f"{ZIP_ROOT}/references/PROMPT_FRAMEWORK.md",
        }
        if not expected.issubset(names):
            raise ValueError("ZIP is missing a required skill file or reference.")
        packaged_skill = archive.read(f"{ZIP_ROOT}/SKILL.md").decode("utf-8")
        frontmatter_match = re.match(r"\A---\r?\n(.*?)\r?\n---", packaged_skill, flags=re.DOTALL)
        if not frontmatter_match:
            raise ValueError("Packaged SKILL.md has invalid frontmatter.")
        for line in frontmatter_match.group(1).splitlines():
            key_match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):", line)
            if key_match and key_match.group(1) not in STANDARD_KEYS:
                raise ValueError(f"Non-standard frontmatter key leaked into ZIP: {key_match.group(1)}")
        if "allowed-tools:" in frontmatter_match.group(1):
            raise ValueError("The packaged skill must not include allowed-tools.")

    print(f"Created Claude chat skill package: {output}")
    print(f"Validated {len(files)} Markdown file(s); Claude Code-only invocation fields were removed.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist/prompt-refiner.zip"),
        help="ZIP output path (default: dist/prompt-refiner.zip, relative to repository root).",
    )
    args = parser.parse_args()
    try:
        return build_package(args.output)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"PACKAGE ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
