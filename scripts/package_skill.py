#!/usr/bin/env python3
"""Build separate Claude chat-compatible ZIPs for the repository skills."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "prompt-refiner": {
        "directory": ROOT / ".claude" / "skills" / "prompt-refiner",
        "required": {
            "SKILL.md",
            "references/PROMPT_FRAMEWORK.md",
            "references/APPLICATION_BUILDING.md",
            "references/UI_BUILDING.md",
            "references/GITHUB_AGENT_SAFETY.md",
        },
    },
    "app-discovery": {
        "directory": ROOT / ".claude" / "skills" / "app-discovery",
        "required": {
            "SKILL.md",
            "references/PALETTE_AND_CONTRAST.md",
            "references/COMPETITOR_RESEARCH.md",
            "references/BACKEND_OPTIONS.md",
            "references/TOKEN_SAVERS.md",
            "references/DESIGN_BAR.md",
        },
    },
}
STANDARD_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CLAUDE_CODE_ONLY_KEYS = {"user-invocable", "disable-model-invocation"}


def make_chat_compatible_skill(source: str) -> str:
    """Keep standard Agent Skills fields and remove Claude Code-only controls."""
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
                raise ValueError(f"Unsupported frontmatter key for Claude chat packaging: {current_key!r}.")
            if current_key == "allowed-tools":
                raise ValueError("Do not package allowed-tools; skills must not pre-authorize tools.")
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
        key for key in required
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


def iter_skill_files(skill_dir: Path) -> Iterable[Path]:
    if not skill_dir.is_dir():
        raise FileNotFoundError(f"Skill folder not found: {skill_dir}")
    markdown_files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Symbolic links are not allowed in a distributable skill: {path}")
        if path.is_dir():
            continue
        if path.suffix.lower() != ".md":
            raise ValueError(f"Only Markdown files may be included in Claude chat packages: {path}")
        markdown_files.append(path)
    if not markdown_files or not (skill_dir / "SKILL.md").is_file():
        raise ValueError(f"The skill package must contain SKILL.md: {skill_dir}")
    return markdown_files


def build_package(skill_name: str, output: Path) -> int:
    spec = SKILLS[skill_name]
    skill_dir: Path = spec["directory"]
    output = output if output.is_absolute() else ROOT / output
    output = output.resolve()
    if output.is_relative_to(skill_dir.resolve()):
        raise ValueError("Output ZIP must not be written inside the source skill directory.")

    files = list(iter_skill_files(skill_dir))
    relative_names = {path.relative_to(skill_dir).as_posix() for path in files}
    missing = spec["required"] - relative_names
    if missing:
        raise ValueError(f"{skill_name} package is missing required files: {sorted(missing)}")
    if relative_names != spec["required"]:
        extra = sorted(relative_names - spec["required"])
        raise ValueError(f"{skill_name} package contains unapproved/unexpected files: {extra}")

    output.parent.mkdir(parents=True, exist_ok=True)
    source_skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    packaged_skill_text = make_chat_compatible_skill(source_skill)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(skill_dir)
            archive_name = f"{skill_name}/{relative.as_posix()}"
            data = packaged_skill_text.encode("utf-8") if relative.as_posix() == "SKILL.md" else path.read_bytes()
            info = zipfile.ZipInfo(archive_name, date_time=(2024, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)

    with zipfile.ZipFile(output, "r") as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"ZIP validation failed at {bad_member}.")
        expected = {f"{skill_name}/{name}" for name in spec["required"]}
        actual = set(archive.namelist())
        if actual != expected:
            raise ValueError(f"{skill_name} ZIP member mismatch. Expected {sorted(expected)}, got {sorted(actual)}.")
        packaged_skill = archive.read(f"{skill_name}/SKILL.md").decode("utf-8")
        frontmatter_match = re.match(r"\A---\r?\n(.*?)\r?\n---", packaged_skill, flags=re.DOTALL)
        if not frontmatter_match:
            raise ValueError("Packaged SKILL.md has invalid frontmatter.")
        for line in frontmatter_match.group(1).splitlines():
            key_match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):", line)
            if key_match and key_match.group(1) not in STANDARD_KEYS:
                raise ValueError(f"Non-standard frontmatter key leaked into ZIP: {key_match.group(1)}")
        if re.search(r"(?m)^allowed-tools\s*:", frontmatter_match.group(1)):
            raise ValueError("The packaged skill must not include allowed-tools.")
        source_fm = source_skill.split("---", 2)[1]
        source_description = re.search(r"(?m)^description:\s*(.+)$", source_fm)
        packaged_description = re.search(r"(?m)^description:\s*(.+)$", frontmatter_match.group(1))
        if not source_description or not packaged_description or source_description.group(1) != packaged_description.group(1):
            raise ValueError(f"{skill_name} chat ZIP changed the source description.")

    print(f"Created Claude chat skill package: {output}")
    print(f"Validated {len(files)} Markdown file(s) for {skill_name}; Claude Code-only invocation fields were removed.")
    if skill_name == "app-discovery":
        print("PASS: App Discovery description is unchanged in the chat ZIP.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist/prompt-refiner.zip"),
        help="Prompt Refiner ZIP output path (default: dist/prompt-refiner.zip).",
    )
    parser.add_argument(
        "--app-discovery-output",
        type=Path,
        default=Path("dist/app-discovery.zip"),
        help="App Discovery ZIP output path (default: dist/app-discovery.zip).",
    )
    args = parser.parse_args()
    try:
        build_package("prompt-refiner", args.output)
        build_package("app-discovery", args.app_discovery_output)
        return 0
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"PACKAGE ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
