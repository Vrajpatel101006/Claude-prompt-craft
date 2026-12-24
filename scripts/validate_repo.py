#!/usr/bin/env python3
"""Validate repository-local Markdown links and required project files."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
REQUIRED = [
    "README.md",
    "SECURITY.md",
    "docs/CLAUDE_DIRECTORY_SUBMISSION.md",
    "assets/brand/claude-prompt-craft-logo.svg",
    "plugins/app-discovery/.claude-plugin/plugin.json",
    "plugins/app-discovery/README.md",
    "plugins/app-discovery/skills/app-discovery/SKILL.md",
    "plugins/prompt-refiner/.claude-plugin/plugin.json",
    "plugins/prompt-refiner/README.md",
    "plugins/prompt-refiner/skills/prompt-refiner/SKILL.md",
    "scripts/validate_directory_plugins.py",
    ".github/dependabot.yml",
    ".claude/skills/prompt-refiner/SKILL.md",
    ".claude/skills/prompt-refiner/references/PROMPT_FRAMEWORK.md",
    ".claude/skills/prompt-refiner/references/APPLICATION_BUILDING.md",
    ".claude/skills/prompt-refiner/references/UI_BUILDING.md",
    ".claude/skills/prompt-refiner/references/GITHUB_AGENT_SAFETY.md",
    ".claude/skills/app-discovery/SKILL.md",
    ".claude/skills/app-discovery/references/PALETTE_AND_CONTRAST.md",
    ".claude/skills/app-discovery/references/COMPETITOR_RESEARCH.md",
    ".claude/skills/app-discovery/references/BACKEND_OPTIONS.md",
    ".claude/skills/app-discovery/references/TOKEN_SAVERS.md",
    ".claude/skills/app-discovery/references/DESIGN_BAR.md",
    "docs/PROMPT_ENGINEERING_GUIDE.md",
    "docs/VIDEO_NOTES.md",
    "docs/MODEL_SPECIFIC_GUIDANCE.md",
    "docs/FAILURE_CASES.md",
    "docs/SECURITY_SETTINGS.md",
    "tests/prompt_refiner_cases.json",
    "tests/app_discovery_cases.json",
    "tests/eval_self_test_samples.json",
    "tests/IMPLEMENTATION_SCENARIOS.md",
    "tests/CLAUDE_CHAT_SMOKE_TESTS.md",
    "scripts/run_prompt_evals.py",
    "scripts/measure_tokens.py",
    "scripts/package_skill.py",
    "scripts/test_installers.py",
    "install-skill.ps1",
    "install-skill.sh",
    "CHANGELOG.md",
]


def check_required_files() -> list[str]:
    missing = [item for item in REQUIRED if not (ROOT / item).exists()]
    return [f"Missing required file: {item}" for item in missing]


def check_internal_markdown_links() -> list[str]:
    errors: list[str] = []
    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules", "dist"} for part in markdown.parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(content):
            target = raw_target.strip().strip("<>")
            if not target or target.startswith("#"):
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            path_text = unquote(parsed.path)
            if not path_text:
                continue
            resolved = (markdown.parent / path_text).resolve()
            if not resolved.exists():
                relative = markdown.relative_to(ROOT)
                errors.append(f"{relative}: broken local link -> {target}")
    return errors


def main() -> int:
    errors = check_required_files() + check_internal_markdown_links()
    if errors:
        for error in errors:
            print("ERROR:", error)
        print(f"Validation failed with {len(errors)} error(s).")
        return 1
    markdown_files = list(ROOT.rglob("*.md"))
    print(f"PASS: required files exist and local Markdown links resolve ({len(markdown_files)} Markdown files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
