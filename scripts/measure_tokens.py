#!/usr/bin/env python3
"""Estimate App Discovery instruction/template tokens against a git baseline."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
APP_SKILL = ".claude/skills/app-discovery/SKILL.md"
PROMPT_SKILL = ".claude/skills/prompt-refiner/SKILL.md"
PALETTE = ".claude/skills/app-discovery/references/PALETTE_AND_CONTRAST.md"
COMPETITORS = ".claude/skills/app-discovery/references/COMPETITOR_RESEARCH.md"
BACKEND = ".claude/skills/app-discovery/references/BACKEND_OPTIONS.md"
TOKEN_SAVERS = ".claude/skills/app-discovery/references/TOKEN_SAVERS.md"
DESIGN_BAR = ".claude/skills/app-discovery/references/DESIGN_BAR.md"
APP_SKILL_WORD_CAP = 900

class PathSpec(NamedTuple):
    label: str
    references: tuple[str, ...]
    direct: bool = False
    token_saver: bool = False
    free_text_edit: bool = False

PATHS = (
    PathSpec("(a) direct build with no planning", (DESIGN_BAR,), direct=True),
    PathSpec("(b) guided, no research", (PALETTE, DESIGN_BAR, BACKEND)),
    PathSpec("(c) guided with research", (PALETTE, DESIGN_BAR, BACKEND, COMPETITORS)),
    PathSpec("(d) Claude Code with token-saver block after requirements", (PALETTE, DESIGN_BAR, BACKEND, TOKEN_SAVERS), token_saver=True),
    PathSpec("(e) guided with one free-text edit", (PALETTE, DESIGN_BAR, BACKEND), free_text_edit=True),
)
COMPETITOR_TABLE_SAMPLE = """**Competitors:**
| Product | Evidence | Fit |
| Alpha | Confirmed | Similar workflow |
| Beta | Inferred | Partial overlap |
| Gamma | Unknown | Needs verification |"""
EDIT_CONFIRMATION = """1) Product and platform: {confirmed choice}
2) Audience and goal: {confirmed choice}
3) Core and optional features: {confirmed choices}
4) Palette and contrast: {name and four hex tokens}
5) Backend and storage: {confirmed choice}
6) Motion, icons, imagery, and logo: {confirmed choices}
7) Research, integrations, and constraints: {confirmed choices}
8) Dropped items and unresolved limits: {list}
ok?"""

def show(ref: str, path: str) -> str:
    result = subprocess.run(
        ["git", "show", f"{ref}:{path}"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise ValueError(f"Cannot read {path} from baseline {ref}: {result.stderr.strip()}")
    return result.stdout

def show_optional(ref: str, path: str) -> str:
    """Return the baseline file, or empty when the baseline predates it (zero tokens before)."""
    result = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, text=True, capture_output=True, check=False)
    return "" if result.returncode else result.stdout


def read_current(path: str) -> str:
    file_path = ROOT / path
    if not file_path.is_file():
        raise ValueError(f"Required file is missing: {path}")
    return file_path.read_text(encoding="utf-8")

def frontmatter_value(source: str, key: str) -> str:
    if not source.startswith("---\n"):
        raise ValueError("Skill file does not start with YAML frontmatter.")
    parts = source.split("---", 2)
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.+)$", parts[1])
    if not match:
        raise ValueError(f"Missing frontmatter field: {key}")
    return match.group(1).strip()

def skill_body(source: str) -> str:
    parts = source.split("---", 2)
    if len(parts) < 3:
        raise ValueError("Invalid skill frontmatter.")
    return parts[2].strip()

def marked(source: str, start: str, end: str) -> str:
    match = re.search(re.escape(start) + r"(.*?)" + re.escape(end), source, flags=re.DOTALL)
    if not match:
        raise ValueError(f"Missing template marker: {start}")
    return match.group(1).strip()

def words(source: str) -> int:
    return len(source.split())

def token_estimate(characters: int) -> int:
    return round(characters / 4)

def baseline_output(baseline_skill: str) -> tuple[str, str, str]:
    mode = re.search(
        r"(?m)^\s*> Before I build this, how would you like to proceed\?.*?(?=\n\s*## Guided discovery rules)",
        baseline_skill,
        flags=re.DOTALL,
    )
    brief = re.search(
        r"(?m)^## Stage 1 — App brief\s*\n\n(.*?)(?=\n## Stage 2)",
        baseline_skill,
        flags=re.DOTALL,
    )
    stage_nine = re.search(
        r"(?m)^## Stage 9 — Decision summary and confirmation\s*\n\n(.*?)(?=\n## After Stage 9)",
        baseline_skill,
        flags=re.DOTALL,
    )
    if not mode or not brief or not stage_nine:
        raise ValueError("Baseline App Discovery file is missing the legacy mode, brief, or Stage 9 sections.")
    return mode.group(0).strip(), brief.group(1).strip(), stage_nine.group(1).strip()

def scenario_characters(
    prompt_description: str,
    app_description: str,
    app_instructions: str,
    references: dict[str, str],
    message_one: str,
    message_two: str,
    edit_confirmation: str = "",
) -> dict[str, int]:
    pieces = {
        "both descriptions": len(prompt_description) + len(app_description),
        "loaded SKILL.md instructions": len(app_instructions),
        "references read": sum(len(references[path]) for path in references),
        "Message 1": len(message_one),
        "Message 2": len(message_two),
        "edit confirmation": len(edit_confirmation),
    }
    return {key: token_estimate(value) for key, value in pieces.items()}

def measure(baseline: str) -> tuple[list[tuple[str, dict[str, int], dict[str, int]]], float]:
    baseline_app = show(baseline, APP_SKILL)
    baseline_prompt = show(baseline, PROMPT_SKILL)
    baseline_descriptions = (
        frontmatter_value(baseline_prompt, "description"),
        frontmatter_value(baseline_app, "description"),
    )
    baseline_mode, baseline_brief, baseline_stage_nine = baseline_output(baseline_app)
    legacy_saver_ref = show(baseline, TOKEN_SAVERS)

    current_app = read_current(APP_SKILL)
    current_prompt = read_current(PROMPT_SKILL)
    current_descriptions = (
        frontmatter_value(current_prompt, "description"),
        frontmatter_value(current_app, "description"),
    )
    current_message_one = marked(current_app, "<!-- MESSAGE_1_TEMPLATE_START -->", "<!-- MESSAGE_1_TEMPLATE_END -->")
    current_message_two = marked(current_app, "<!-- MESSAGE_2_TEMPLATE_START -->", "<!-- MESSAGE_2_TEMPLATE_END -->")
    current_message_two_without_competitors = re.sub(r"(?m)^\*\*Competitors:\*\*.*$", "", current_message_two).strip()
    current_saver_block = marked(current_app, "<!-- TOKEN_SAVER_BLOCK_START -->", "<!-- TOKEN_SAVER_BLOCK_END -->")
    current_edit_confirmation = EDIT_CONFIRMATION

    results: list[tuple[str, dict[str, int], dict[str, int]]] = []
    for spec in PATHS:
        before_refs = {path: show_optional(baseline, path) for path in spec.references}
        after_refs = {path: read_current(path) for path in spec.references}
        if spec.token_saver:
            before_refs[TOKEN_SAVERS] = legacy_saver_ref
        before_msg1 = "" if spec.direct else baseline_mode
        before_msg2 = "" if spec.direct else baseline_brief
        before_edit = baseline_stage_nine if spec.free_text_edit else ""
        after_msg1 = "" if spec.direct else current_message_one
        after_msg2 = "" if spec.direct else current_message_two_without_competitors + (("\n" + current_saver_block) if spec.token_saver else "")
        if not spec.direct and COMPETITORS in spec.references:
            after_msg2 += "\n" + COMPETITOR_TABLE_SAMPLE
        after_edit = current_edit_confirmation if spec.free_text_edit else ""
        before = scenario_characters(
            baseline_descriptions[0], baseline_descriptions[1], skill_body(baseline_app),
            before_refs, before_msg1, before_msg2, before_edit,
        )
        after = scenario_characters(
            current_descriptions[0], current_descriptions[1], skill_body(current_app),
            after_refs, after_msg1, after_msg2, after_edit,
        )
        results.append((spec.label, before, after))

    b_before = sum(results[1][1].values())
    b_after = sum(results[1][2].values())
    reduction = 0.0 if not b_before else 1 - (b_after / b_before)
    return results, reduction

def validate_limits() -> None:
    app = read_current(APP_SKILL)
    prompt = read_current(PROMPT_SKILL)
    descriptions = {
        "App Discovery": words(frontmatter_value(app, "description")),
        "Prompt Refiner": words(frontmatter_value(prompt, "description")),
    }
    for name, count in descriptions.items():
        if count > 60:
            raise ValueError(f"{name} description is over 60 words ({count}).")
    app_words = words(app)
    if app_words > APP_SKILL_WORD_CAP:
        raise ValueError(f"App Discovery SKILL.md is over {APP_SKILL_WORD_CAP} words ({app_words}).")
    message_one = marked(app, "<!-- MESSAGE_1_TEMPLATE_START -->", "<!-- MESSAGE_1_TEMPLATE_END -->")
    message_two = marked(app, "<!-- MESSAGE_2_TEMPLATE_START -->", "<!-- MESSAGE_2_TEMPLATE_END -->")
    saver = marked(app, "<!-- TOKEN_SAVER_BLOCK_START -->", "<!-- TOKEN_SAVER_BLOCK_END -->")
    limits = {
        "Message 1": (words(message_one), 150),
        "Token-saver block": (words(saver), 45),
        "Message 2 template": (words(message_two), 500),
        "Message 2 without competitor table": (words(re.sub(r"(?m)^\*\*Competitors:\*\*.*$", "", message_two).strip()), 400),
        "Message 2 with sample competitor table": (words(re.sub(r"(?m)^\*\*Competitors:\*\*.*$", "", message_two).strip() + "\n" + COMPETITOR_TABLE_SAMPLE), 500),
    }
    if "**Risk:**" not in message_two:
        raise ValueError("Message 2 must include its Risk/confidence field.")
    for name, (count, cap) in limits.items():
        if count > cap:
            raise ValueError(f"{name} exceeds {cap} words ({count}).")
    reference_caps = {
        PALETTE: 400,
        COMPETITORS: 200,
        BACKEND: 250,
        TOKEN_SAVERS: 700,
        DESIGN_BAR: 350,
    }
    for path, cap in reference_caps.items():
        count = words(read_current(path))
        if count > cap:
            raise ValueError(f"{path} exceeds {cap} words ({count}).")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True, help="Baseline git commit SHA or ref (for example, the main commit before this branch).")
    args = parser.parse_args()
    try:
        validate_limits()
        results, reduction = measure(args.baseline)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("Token estimate: characters / 4; both skill descriptions are included, but only App Discovery SKILL.md is loaded for these new-app paths.")
    print(f"Baseline: {args.baseline}")
    print("| Path | Before | After | Reduction |")
    print("|---|---:|---:|---:|")
    for label, before, after in results:
        before_total = sum(before.values())
        after_total = sum(after.values())
        change = 0.0 if not before_total else 1 - after_total / before_total
        print(f"| {label} | {before_total:,} | {after_total:,} | {change:.1%} |")
        print(f"  Before breakdown: {before}")
        print(f"  After breakdown:  {after}")
    failed_paths: list[str] = []
    for index, (label, before, after) in enumerate(results):
        if index >= 4:
            continue  # Path (e) is informational, not part of the 50% gate.
        before_total = sum(before.values())
        after_total = sum(after.values())
        reduction = 0.0 if not before_total else 1 - after_total / before_total
        verdict = "PASS" if reduction >= 0.5 else "FAIL"
        print(f"{verdict}: {label} reduction is {reduction:.1%} (required: at least 50%).")
        if reduction < 0.5:
            failed_paths.append(label)
    if failed_paths:
        return 1
    print("PASS: App Discovery word limits, both descriptions, message templates, and all reference caps are within limits.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
