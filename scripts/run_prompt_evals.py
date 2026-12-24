#!/usr/bin/env python3
"""Validate Prompt Refiner eval definitions or run them through Claude Code CLI."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / "tests" / "prompt_refiner_cases.json"
SAMPLES_FILE = ROOT / "tests" / "eval_self_test_samples.json"
SKILL_FILE = ROOT / ".claude" / "skills" / "prompt-refiner" / "SKILL.md"
APP_CASES_FILE = ROOT / "tests" / "app_discovery_cases.json"
APP_SKILL_WORD_CAP = 900
APP_DESIGN_BAR_FILE = ROOT / ".claude" / "skills" / "app-discovery" / "references" / "DESIGN_BAR.md"
APP_SKILL_FILE = ROOT / ".claude" / "skills" / "app-discovery" / "SKILL.md"
APPLICATION_BUILDING_REFERENCE_FILE = ROOT / ".claude" / "skills" / "prompt-refiner" / "references" / "APPLICATION_BUILDING.md"
UI_BUILDING_REFERENCE_FILE = ROOT / ".claude" / "skills" / "prompt-refiner" / "references" / "UI_BUILDING.md"
GITHUB_SAFETY_REFERENCE_FILE = ROOT / ".claude" / "skills" / "prompt-refiner" / "references" / "GITHUB_AGENT_SAFETY.md"
VALID_CHECKS = {"contains_any", "contains_all", "not_contains", "max_words", "regex", "not_regex", "at_least_n_groups", "max_matches"}
VALID_INVOCATIONS = {"prompt_only", "raw"}


def load_cases() -> dict[str, Any]:
    data = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("cases"), list) or not data["cases"]:
        raise ValueError("Unsupported or empty eval schema.")
    seen: set[str] = set()
    for case in data["cases"]:
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id or case_id in seen:
            raise ValueError(f"Missing or duplicate case id: {case_id!r}")
        seen.add(case_id)
        if not isinstance(case.get("input"), str) or not case["input"].strip():
            raise ValueError(f"{case_id}: input must be a non-empty string.")
        if not isinstance(case.get("checks"), list) or not case["checks"]:
            raise ValueError(f"{case_id}: at least one check is required.")
        invocation = case.get("invocation", "prompt_only")
        if invocation not in VALID_INVOCATIONS:
            raise ValueError(f"{case_id}: invocation must be one of {sorted(VALID_INVOCATIONS)}.")
        for check in case["checks"]:
            kind = check.get("type")
            if kind not in VALID_CHECKS:
                raise ValueError(f"{case_id}: unsupported check type {kind!r}.")
            if kind == "max_words":
                if not isinstance(check.get("value"), int) or check["value"] <= 0:
                    raise ValueError(f"{case_id}: max_words value must be a positive integer.")
            elif kind in {"contains_any", "contains_all", "not_contains"}:
                value = check.get("value")
                if not isinstance(value, list) or not value or not all(isinstance(v, str) for v in value):
                    raise ValueError(f"{case_id}: {kind} expects a non-empty list of strings.")
            elif kind in {"regex", "not_regex"}:
                if not isinstance(check.get("value"), str):
                    raise ValueError(f"{case_id}: {kind} expects a regular-expression string.")
                re.compile(check["value"])
            elif kind == "at_least_n_groups":
                groups = check.get("groups")
                minimum = check.get("min")
                if not isinstance(groups, list) or not groups:
                    raise ValueError(f"{case_id}: at_least_n_groups expects a non-empty list of term groups.")
                if any(not isinstance(group, list) or not group or not all(isinstance(v, str) and v for v in group) for group in groups):
                    raise ValueError(f"{case_id}: each term group must be a non-empty list of strings.")
                if not isinstance(minimum, int) or not 1 <= minimum <= len(groups):
                    raise ValueError(f"{case_id}: at_least_n_groups min must be between 1 and the number of groups.")
            elif kind == "max_matches":
                if not isinstance(check.get("pattern"), str) or not isinstance(check.get("value"), int) or check["value"] < 0:
                    raise ValueError(f"{case_id}: max_matches expects a regex pattern and a non-negative integer value.")
                re.compile(check["pattern"])
    return data


def validate_skill_frontmatter() -> list[str]:
    text = SKILL_FILE.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter.")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("SKILL.md frontmatter is not closed.")
    frontmatter = parts[1]
    required = {
        "name": r"(?m)^name:\s*prompt-refiner\s*$",
        "description": r"(?m)^description:\s*.+$",
        "compatibility": r"(?m)^compatibility:\s*.+$",
        "user-invocable": r"(?m)^user-invocable:\s*true\s*$",
        "disable-model-invocation": r"(?m)^disable-model-invocation:\s*true\s*$",
    }
    missing = [key for key, pattern in required.items() if not re.search(pattern, frontmatter)]
    if missing:
        raise ValueError("Missing or incorrect skill frontmatter keys: " + ", ".join(missing))
    description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
    if not description or "user explicitly asks you to" not in description.group(1).lower():
        raise ValueError("Skill description must require an explicit user request.")
    if len(description.group(1).split()) > 60:
        raise ValueError("Prompt Refiner description must not exceed 60 words.")
    if re.search(r"(?m)^allowed-tools\s*:", frontmatter):
        raise ValueError("Do not add allowed-tools; the skill must not pre-authorize tools.")
    skill_body = parts[2].lower()
    for phrase in ("prompt only", "refine and run", "give me the prompt", "read the intended action"):
        if phrase not in skill_body:
            raise ValueError(f"SKILL.md must document the mode phrase: {phrase!r}")
    reference_loads = {
        "application-building": ("references/application_building.md", APPLICATION_BUILDING_REFERENCE_FILE),
        "ui-building": ("references/ui_building.md", UI_BUILDING_REFERENCE_FILE),
        "github-safety": ("references/github_agent_safety.md", GITHUB_SAFETY_REFERENCE_FILE),
    }
    for label, (reference_path, file_path) in reference_loads.items():
        if reference_path not in skill_body:
            raise ValueError(f"SKILL.md must conditionally load the {label} reference.")
        if not file_path.is_file():
            raise ValueError(f"Missing Prompt Refiner reference: {file_path.relative_to(ROOT)}")
    application_guidance = APPLICATION_BUILDING_REFERENCE_FILE.read_text(encoding="utf-8").lower()
    for phrase in ("## building applications and software", "never fake a required layer", "protect data integrity", "handle environment limits"):
        if phrase not in application_guidance:
            raise ValueError(f"Application-building reference is missing required guidance: {phrase!r}")
    for phrase in ("readable dates", "distinct empty state", "overdue indicator", "focus retention", "never automatically overwrite", "backup"):
        if phrase not in application_guidance:
            raise ValueError(f"Application-building reference is missing its finish check: {phrase!r}")
    ui_guidance = UI_BUILDING_REFERENCE_FILE.read_text(encoding="utf-8").lower()
    if "## building new ui" not in ui_guidance:
        raise ValueError("UI-building reference must retain the Building new UI section.")
    for phrase in ("never invent personal", "320px", "390px", "dead href", "rendered page"):
        if phrase not in ui_guidance:
            raise ValueError(f"UI-building reference is missing required guidance: {phrase!r}")
    github_guidance = GITHUB_SAFETY_REFERENCE_FILE.read_text(encoding="utf-8").lower()
    if "## github agent safety policy" not in github_guidance:
        raise ValueError("GitHub safety reference must retain its policy section.")
    for phrase in ("never merge", "files changed", "repository administration", "least privilege", "never request or expose credentials"):
        if phrase not in github_guidance:
            raise ValueError(f"GitHub safety reference is missing required policy: {phrase!r}")
    if "every substantive user task" in frontmatter.lower():
        raise ValueError("The default skill description must not trigger on every substantive task.")
    return list(required) + ["no-allowed-tools"]



def load_app_discovery_cases() -> dict[str, Any]:
    data = json.loads(APP_CASES_FILE.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("cases"), list) or not data["cases"]:
        raise ValueError("Unsupported or empty App Discovery eval schema.")
    seen: set[str] = set()
    for case in data["cases"]:
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id or case_id in seen:
            raise ValueError(f"App Discovery: missing or duplicate case id: {case_id!r}")
        seen.add(case_id)
        if not isinstance(case.get("input"), str) or not case["input"].strip():
            raise ValueError(f"App Discovery {case_id}: input must be a non-empty string.")
        if not isinstance(case.get("checks"), list) or not case["checks"]:
            raise ValueError(f"App Discovery {case_id}: at least one check is required.")
        for check in case["checks"]:
            kind = check.get("type")
            if kind not in VALID_CHECKS:
                raise ValueError(f"App Discovery {case_id}: unsupported check type {kind!r}.")
            if kind in {"contains_any", "contains_all", "not_contains"}:
                value = check.get("value")
                if not isinstance(value, list) or not value or not all(isinstance(v, str) for v in value):
                    raise ValueError(f"App Discovery {case_id}: {kind} expects a non-empty list of strings.")
            elif kind in {"regex", "not_regex"}:
                if not isinstance(check.get("value"), str):
                    raise ValueError(f"App Discovery {case_id}: {kind} expects a regex string.")
                re.compile(check["value"])
            elif kind == "max_matches":
                if not isinstance(check.get("pattern"), str) or not isinstance(check.get("value"), int) or check["value"] < 0:
                    raise ValueError(f"App Discovery {case_id}: max_matches expects a regex and non-negative limit.")
                re.compile(check["pattern"])
            elif kind == "max_words":
                if not isinstance(check.get("value"), int) or check["value"] <= 0:
                    raise ValueError(f"App Discovery {case_id}: max_words value must be positive.")
            elif kind == "at_least_n_groups":
                groups, minimum = check.get("groups"), check.get("min")
                if not isinstance(groups, list) or not groups or any(not isinstance(g, list) or not g or not all(isinstance(v, str) and v for v in g) for g in groups):
                    raise ValueError(f"App Discovery {case_id}: invalid at_least_n_groups terms.")
                if not isinstance(minimum, int) or not 1 <= minimum <= len(groups):
                    raise ValueError(f"App Discovery {case_id}: invalid at_least_n_groups minimum.")
    return data


def extract_marked_template(source: str, start_marker: str, end_marker: str) -> str:
    pattern = re.escape(start_marker) + r"(.*?)" + re.escape(end_marker)
    match = re.search(pattern, source, flags=re.DOTALL)
    if not match:
        raise ValueError(f"Missing template markers: {start_marker} / {end_marker}")
    return match.group(1).strip()


def validate_app_discovery_contract_phrases(source: str) -> None:
    contract = re.search(r"(?ms)^## Build contract\n(.*?)(?=^## |\Z)", source)
    replies = re.search(r"(?ms)^## Replies and limits\n(.*?)(?=^## |\Z)", source)
    if not contract or not replies:
        raise ValueError("App Discovery build contract or reply rules are missing.")
    required_contract_phrases = (
        "backup before overwriting unreadable data",
        "keyboard focus",
        "reduced motion",
        "never claim unrun checks",
        "avoid rereading unchanged files",
        "fix failures and rerun affected checks",
    )
    missing = [phrase for phrase in required_contract_phrases if phrase not in contract.group(1).lower()]
    if missing:
        raise ValueError("App Discovery Build Quality Contract is missing: " + ", ".join(missing))
    if "skip this" not in replies.group(1).lower():
        raise ValueError('App Discovery Replies and limits is missing "skip this".')


def test_app_discovery_contract_mutations(source: str) -> list[str]:
    """Remove each required line in turn and prove the validator rejects it."""
    targets = (
        "backup before overwriting unreadable data",
        "keyboard focus",
        "reduced motion",
        "skip this",
        "never claim unrun checks",
        "avoid rereading unchanged files",
        "fix failures and rerun affected checks",
    )
    passed: list[str] = []
    rules_start = source.index("## Replies and limits")
    rule_lines = source[rules_start:].splitlines()
    for phrase in targets:
        line = next((row for row in rule_lines if phrase in row.lower()), None)
        if line is None:
            raise ValueError(f"Mutation target not found: {phrase!r}")
        mutated = source.replace(line + "\n", "", 1)
        if mutated == source:
            mutated = source.replace(line, "", 1)
        try:
            validate_app_discovery_contract_phrases(mutated)
        except ValueError:
            passed.append(phrase)
        else:
            raise ValueError(f"Validator accepted removal of: {phrase!r}")
    return passed


DESIGN_SPEC_SLOTS = ("**Design system:**", "**Screens:**", "**Stack:**", "**Responsive + motion:**", "**Acceptance:**", "**Risk:**")
DESIGN_SPEC_BODY_PHRASES = (
    "quality mode",
    "don't worry about tokens",
    "skip the saver block",
    "allow 500 words",
    "references/design_bar.md",
    "token savers come after requirements",
    "never show it in claude.ai chat",
    "or in quality mode",
    "fill every open slot with its recommended default",
    "no further round",
    "unclear choices take the recommended default",
)
DESIGN_BAR_PHRASES = (
    "css variables",
    "clamp()",
    "4.5:1",
    "prefers-color-scheme",
    "360, 768 and 1280",
    "44px",
    "focus-visible",
    "empty state",
    "prefers-reduced-motion",
    "no lorem ipsum",
    "avoid dated or boilerplate looks",
    "acceptance criteria",
)


def validate_app_discovery_design_spec(source: str) -> None:
    """Fail when design/UX requirements gathering or the quality-first flow is weak or incomplete."""
    message_one = extract_marked_template(source, "<!-- MESSAGE_1_TEMPLATE_START -->", "<!-- MESSAGE_1_TEMPLATE_END -->")
    message_two = extract_marked_template(source, "<!-- MESSAGE_2_TEMPLATE_START -->", "<!-- MESSAGE_2_TEMPLATE_END -->")
    for field in ("App type/platform", "Audience + goal", "real users/customers or personal", "Visual direction", "Key screens", "Stack + skill level + budget"):
        if field not in message_one:
            raise ValueError(f"Message 1 must gather requirements first: missing {field!r}.")
    if "Token savers" in message_one:
        raise ValueError("The token-saver question must not appear in Message 1; requirements come first.")
    for slot in DESIGN_SPEC_SLOTS:
        if slot not in message_two:
            raise ValueError(f"Message 2 is missing the required design/UX spec slot {slot!r}.")
    if "1) {testable criterion} 2) {testable criterion} 3) {testable criterion}" not in message_two or "{up to five}" not in message_two:
        raise ValueError("Message 2 Acceptance must require at least three testable criteria.")
    if "360/768/1280" not in message_two:
        raise ValueError("Message 2 Responsive + motion must name the 360/768/1280 breakpoints.")
    body = source.lower()
    for phrase in DESIGN_SPEC_BODY_PHRASES:
        if phrase not in body:
            raise ValueError(f"App Discovery quality-first flow is missing: {phrase!r}.")
    saver_index = source.find("<!-- TOKEN_SAVER_BLOCK_START -->")
    message_two_end = source.find("<!-- MESSAGE_2_TEMPLATE_END -->")
    if saver_index < 0 or saver_index < message_two_end:
        raise ValueError("The token-saver block must come after Message 2, never before requirements are gathered.")
    saver = extract_marked_template(source, "<!-- TOKEN_SAVER_BLOCK_START -->", "<!-- TOKEN_SAVER_BLOCK_END -->")
    if len(saver.split()) > 45:
        raise ValueError(f"The token-saver block exceeds 45 words ({len(saver.split())}).")


def validate_design_bar_text(text: str) -> None:
    lowered = text.lower()
    missing = [phrase for phrase in DESIGN_BAR_PHRASES if phrase not in lowered]
    if missing:
        raise ValueError("DESIGN_BAR.md is missing: " + ", ".join(missing))
    count = len(text.split())
    if count > 350:
        raise ValueError(f"DESIGN_BAR.md exceeds its 350-word cap ({count}).")


def test_app_discovery_design_mutations(source: str, design_bar: str) -> list[str]:
    """Remove each required design/UX element in turn and prove the validators reject it."""
    passed: list[str] = []
    line_targets = (
        "**Design system:**", "**Screens:**", "**Stack:**", "**Responsive + motion:**", "**Acceptance:**", "**Risk:**",
        "Visual direction", "Key screens", "Quality mode:", "Token savers come after requirements",
        "fill every open slot with its recommended default", "unclear choices take the recommended default",
    )
    for target in line_targets:
        line = next((row for row in source.splitlines() if target in row), None)
        if line is None:
            raise ValueError(f"Mutation target not found: {target!r}")
        mutated = source.replace(line + "\n", "", 1)
        try:
            validate_app_discovery_design_spec(mutated)
        except ValueError:
            passed.append(target)
        else:
            raise ValueError(f"Validator accepted removal of the line containing: {target!r}")
    mutated = source.replace("references/DESIGN_BAR.md", "")
    try:
        validate_app_discovery_design_spec(mutated)
    except ValueError:
        passed.append("references/DESIGN_BAR.md")
    else:
        raise ValueError("Validator accepted removal of every references/DESIGN_BAR.md pointer.")
    block = extract_marked_template(source, "<!-- TOKEN_SAVER_BLOCK_START -->", "<!-- TOKEN_SAVER_BLOCK_END -->")
    early = source.replace("<!-- TOKEN_SAVER_BLOCK_START -->\n" + block + "\n<!-- TOKEN_SAVER_BLOCK_END -->\n", "")
    early = early.replace("<!-- MESSAGE_1_TEMPLATE_START -->", "<!-- TOKEN_SAVER_BLOCK_START -->\n" + block + "\n<!-- TOKEN_SAVER_BLOCK_END -->\n<!-- MESSAGE_1_TEMPLATE_START -->", 1)
    try:
        validate_app_discovery_design_spec(early)
    except ValueError:
        passed.append("token-saver moved before requirements")
    else:
        raise ValueError("Validator accepted the token-saver block placed before requirements.")
    for phrase in DESIGN_BAR_PHRASES:
        mutated_bar = re.sub(re.escape(phrase), "", design_bar, flags=re.IGNORECASE)
        if mutated_bar == design_bar:
            raise ValueError(f"Design bar mutation target not found: {phrase!r}")
        try:
            validate_design_bar_text(mutated_bar)
        except ValueError:
            passed.append("design bar: " + phrase)
        else:
            raise ValueError(f"Validator accepted DESIGN_BAR.md without: {phrase!r}")
    return passed



def validate_app_discovery_frontmatter() -> list[str]:
    source = APP_SKILL_FILE.read_text(encoding="utf-8")
    validate_app_discovery_contract_phrases(source)
    validate_app_discovery_design_spec(source)
    validate_design_bar_text(APP_DESIGN_BAR_FILE.read_text(encoding="utf-8"))
    if not source.startswith("---\n"):
        raise ValueError("App Discovery SKILL.md must start with YAML frontmatter.")
    parts = source.split("---", 2)
    if len(parts) < 3:
        raise ValueError("App Discovery SKILL.md frontmatter is not closed.")
    frontmatter = parts[1]
    required = {
        "name": r"(?m)^name:\s*app-discovery\s*$",
        "description": r"(?m)^description:\s*.+$",
        "compatibility": r"(?m)^compatibility:\s*.+$",
        "user-invocable": r"(?m)^user-invocable:\s*true\s*$",
    }
    missing = [key for key, pattern in required.items() if not re.search(pattern, frontmatter)]
    if missing:
        raise ValueError("App Discovery missing or incorrect frontmatter keys: " + ", ".join(missing))
    if re.search(r"(?m)^disable-model-invocation\s*:", frontmatter):
        raise ValueError("App Discovery must not disable model invocation.")
    if re.search(r"(?m)^allowed-tools\s*:", frontmatter):
        raise ValueError("Do not add allowed-tools to App Discovery.")
    description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
    if not description:
        raise ValueError("App Discovery description is required.")
    description_words = len(description.group(1).split())
    if description_words > 60:
        raise ValueError(f"App Discovery description exceeds 60 words ({description_words}).")
    description_text = description.group(1).lower()
    for phrase in ("new website", "web app", "mobile app", "application", "once per conversation", "existing-project fixes", "build/ci/compile errors", "prompt-only", "tiny scripts"):
        if phrase not in description_text:
            raise ValueError(f"App Discovery description is missing trigger/exclusion wording: {phrase!r}")
    skill_words = len(source.split())
    if skill_words > APP_SKILL_WORD_CAP:
        raise ValueError(f"App Discovery SKILL.md exceeds {APP_SKILL_WORD_CAP} words ({skill_words}).")

    message_one = extract_marked_template(source, "<!-- MESSAGE_1_TEMPLATE_START -->", "<!-- MESSAGE_1_TEMPLATE_END -->")
    message_two = extract_marked_template(source, "<!-- MESSAGE_2_TEMPLATE_START -->", "<!-- MESSAGE_2_TEMPLATE_END -->")
    token_block = extract_marked_template(source, "<!-- TOKEN_SAVER_BLOCK_START -->", "<!-- TOKEN_SAVER_BLOCK_END -->")
    if len(message_one.split()) > 150:
        raise ValueError(f"Message 1 exceeds 150 words ({len(message_one.split())}).")
    message_two_without_competitors = re.sub(r"(?m)^\*\*Competitors:\*\*.*$", "", message_two).strip()
    if len(message_two.split()) > 500:
        raise ValueError(f"Message 2 template exceeds 500 words ({len(message_two.split())}).")
    if len(message_two_without_competitors.split()) > 400:
        raise ValueError(f"Message 2 without a competitor table exceeds 400 words ({len(message_two_without_competitors.split())}).")
    if "**Risk:**" not in message_two:
        raise ValueError("Message 2 must include the Risk/confidence field.")
    if "max 400 words" not in parts[2].lower() or "500 with competitor table or in quality mode" not in parts[2].lower():
        raise ValueError("App Discovery must document the 400-word Message 2 cap and its 500-word scope.")
    if not message_one.startswith("Reply exactly 'build' to skip planning, or answer these quickly."):
        raise ValueError("Message 1 must use the exact required opening.")
    for phrase in ("App type/platform", "Audience + goal", "Stack + skill level + budget", "real users/customers or personal", "Visual direction", "Key screens"):
        if phrase not in message_one:
            raise ValueError(f"Message 1 is missing a required brief field: {phrase!r}.")
    for phrase in ("**Look**", "**Core:**", "**Optional:**", "**Backend:**", "**Creative:**", 'Reply "ok" to build'):
        if phrase not in message_two:
            raise ValueError(f"Message 2 is missing a required proposal section: {phrase!r}.")
    if message_two.count("[Recommended]") != 1:
        raise ValueError("Message 2 must mark exactly one recommended palette.")
    if source.count("Token savers (optional):") != 1:
        raise ValueError("The token-saver block must appear exactly once, after Message 2.")
    if re.search(r"(?im)^## Stage\s+\d+", source):
        raise ValueError("App Discovery must not retain a staged multi-turn flow.")
    if message_two.count("{name}") != 3 or 'Reply "more"' not in message_two:
        raise ValueError("Message 2 must present three palettes and offer the remaining moods via 'more'.")
    if "{up to five}" not in message_two:
        raise ValueError("Message 2 must limit optional extras to five.")
    if "Alternative:" not in message_two or "two concise lines" not in source:
        raise ValueError("Message 2 must provide a recommended backend option and one alternative, two concise lines each.")
    if "Confirmed/Inferred/Unknown" not in message_two or "at most five lines" not in message_two:
        raise ValueError("Message 2 competitor research must use five lines or fewer and evidence labels.")

    expected_saver = "Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only)."
    if token_block != expected_saver:
        raise ValueError("The token-saver block must match the approved verbatim text.")
    body = parts[2].lower()
    for phrase in ("never show it in claude.ai chat", "hosted sandbox", "own machine", "once per conversation", 'drop it if the user answers "build"', "re-check the selected official docs", "no commands from memory", "never install automatically", "read references/token_savers.md only for"):
        if phrase not in body:
            raise ValueError(f"App Discovery is missing a token-saver safety rule: {phrase!r}.")
    for reference in ("references/palette_and_contrast.md", "references/competitor_research.md", "references/backend_options.md", "references/design_bar.md"):
        if reference not in body:
            raise ValueError(f"App Discovery is missing conditional loading for {reference}.")
    if 'max two assistant messages' not in body or '"ok"/numbered paths' not in body:
        raise ValueError("App Discovery must define the two-message normal path.")
    if "never show more than two" not in body:
        raise ValueError("App Discovery must cap free-text edit confirmations at two.")
    contract = re.search(r"(?ms)^## Build contract\n(.*?)(?=^## |\Z)", source)
    if not contract:
        raise ValueError("App Discovery build contract is missing.")
    contract_items = re.findall(r"(?m)^- ", contract.group(1))
    if len(contract_items) > 12:
        raise ValueError(f"Build contract exceeds 12 one-line items ({len(contract_items)}).")
    contract_text = contract.group(1).lower()
    required_build_guidance = (
        "quality is non-negotiable",
        "fit architecture to complexity",
        "finish core workflows before extras",
        "appropriate persistence",
        "server-side validation",
        "authorization",
        "database constraints",
        "transactions",
        "concurrency controls",
        "role-based navigation",
        "loading, empty, and error states",
        "realistic demo data",
        "first launch",
        "focused tests",
        "real main-workflow checks",
        "never claim unrun checks",
        "references/design_bar.md",
        "acceptance item",
        "first pass",
    )
    missing_guidance = [phrase for phrase in required_build_guidance if phrase not in contract_text]
    if missing_guidance:
        raise ValueError("App Discovery Build Quality Contract is missing: " + ", ".join(missing_guidance))

    reference_caps = {
        "PALETTE_AND_CONTRAST.md": (ROOT / ".claude/skills/app-discovery/references/PALETTE_AND_CONTRAST.md", 400),
        "COMPETITOR_RESEARCH.md": (ROOT / ".claude/skills/app-discovery/references/COMPETITOR_RESEARCH.md", 200),
        "BACKEND_OPTIONS.md": (ROOT / ".claude/skills/app-discovery/references/BACKEND_OPTIONS.md", 250),
        "TOKEN_SAVERS.md": (ROOT / ".claude/skills/app-discovery/references/TOKEN_SAVERS.md", 700),
        "DESIGN_BAR.md": (APP_DESIGN_BAR_FILE, 350),
    }
    for name, (path, cap) in reference_caps.items():
        count = len(path.read_text(encoding="utf-8").split())
        if count > cap:
            raise ValueError(f"{name} exceeds its {cap}-word cap ({count}).")
    return list(required) + ["no-disable-model-invocation", "no-allowed-tools", "description-under-60", "skill-under-900", "fixed-message-templates", "reference-word-caps"]


def validate_only() -> int:
    data = load_cases()
    validate_skill_frontmatter()
    app_data = load_app_discovery_cases()
    validate_app_discovery_frontmatter()
    print(f"PASS: {len(data['cases'])} Prompt Refiner structured eval cases are valid.")
    print(f"PASS: {len(app_data['cases'])} App Discovery structured eval cases are valid.")
    print("PASS: Claude Code invocation is manual-only; skill frontmatter does not pre-authorize tools; prompt-only and refine-and-run modes are documented.")
    print("PASS: standard compatibility metadata is present for Claude chat packaging.")
    print("PASS: App Discovery gathers audience, visual direction, screens, stack, responsive/motion and acceptance criteria before any token-saver prompt.")
    print("PASS: App Discovery has fixed Message 1 and Message 2 templates within word limits; normal build paths use two assistant messages.")
    print("PASS: App Discovery Build Quality Contract requires complexity-fit architecture, working workflows, data integrity, demo verification, and honest testing.")
    print("PASS: numbered edits build without confirmation; free-text confirmations are capped at two lists of eight lines or fewer.")
    print("PASS: token savers are local-agent-only, optional, manually installed, and require current official-doc verification.")
    print("PASS: App Discovery and Prompt Refiner descriptions, skill size, and conditional reference word caps are valid.")
    print("PASS: task-specific application, UI, and GitHub guidance is stored in on-demand reference files.")
    print("PASS: application finish checks cover readable dates, per-view empty states, overdue indicators, focus retention, and backup-before-repair.")
    print("PASS: UI guidance covers truthful personal content, real links, responsive and rendered-page checks.")
    print("PASS: application guidance covers intent, layers, data integrity, environment limits, and honest verification.")
    print("NOTE: these static checks do not prove model behavior; use --live and the implementation scenarios for real-world evaluation.")
    return 0


def self_test() -> int:
    """Check that offline assertions reject weak examples and accept strong ones; not a model run."""
    data = load_cases()
    app_data = load_app_discovery_cases()
    sample_data = json.loads(SAMPLES_FILE.read_text(encoding="utf-8"))
    samples = sample_data["samples"]
    cases = {case["id"]: case for case in data["cases"]}
    app_cases = {case["id"]: case for case in app_data["cases"]}
    problems: list[str] = []

    for case_id, pair in samples.items():
        if case_id not in cases:
            problems.append(f"{case_id}: Prompt Refiner sample refers to an unknown case.")
            continue
        weak = evaluate(extract_prompt(pair["weak"]), cases[case_id]["checks"])
        strong = evaluate(extract_prompt(pair["strong"]), cases[case_id]["checks"])
        if not weak:
            problems.append(f"{case_id}: weak sample unexpectedly passed.")
        if strong:
            problems.append(f"{case_id}: strong sample failed: " + "; ".join(strong))
        if weak and not strong:
            print(f"PASS {case_id}: weak sample rejected; strong sample accepted.")
    expected = {case["id"] for case in data["cases"] if case["category"].startswith(("app-", "existing-app", "mode-", "ambiguity", "environment", "data-integrity", "proportionality"))}
    expected -= {"tiny-question"}
    for case_id in sorted(expected - set(samples)):
        problems.append(f"{case_id}: no Prompt Refiner self-test sample pair.")

    app_samples = sample_data.get("app_discovery_samples")
    if not isinstance(app_samples, dict):
        problems.append("App Discovery sample object is missing.")
        app_samples = {}
    for case_id, pair in app_samples.items():
        if case_id not in app_cases:
            problems.append(f"{case_id}: App Discovery sample refers to an unknown case.")
            continue
        if not isinstance(pair, dict) or not isinstance(pair.get("weak"), str) or not isinstance(pair.get("strong"), str):
            problems.append(f"{case_id}: App Discovery needs weak and strong string samples.")
            continue
        weak = evaluate(extract_prompt(pair["weak"]), app_cases[case_id]["checks"])
        strong = evaluate(extract_prompt(pair["strong"]), app_cases[case_id]["checks"])
        if not weak:
            problems.append(f"{case_id}: App Discovery weak sample unexpectedly passed.")
        if strong:
            problems.append(f"{case_id}: App Discovery strong sample failed: " + "; ".join(strong))
        if weak and not strong:
            print(f"PASS {case_id}: App Discovery weak sample rejected; strong sample accepted.")
    for case_id in sorted(set(app_cases) - set(app_samples)):
        problems.append(f"{case_id}: no App Discovery self-test sample pair.")

    try:
        mutated_phrases = test_app_discovery_contract_mutations(APP_SKILL_FILE.read_text(encoding="utf-8"))
        for phrase in mutated_phrases:
            print(f"PASS mutation: validator rejects removal of '{phrase}'.")
    except (OSError, ValueError) as exc:
        problems.append(f"Build-contract mutation test failed: {exc}")

    try:
        design_mutations = test_app_discovery_design_mutations(
            APP_SKILL_FILE.read_text(encoding="utf-8"), APP_DESIGN_BAR_FILE.read_text(encoding="utf-8")
        )
        print(f"PASS mutation: validators reject removal of each of {len(design_mutations)} design/UX spec requirements.")
    except (OSError, ValueError) as exc:
        problems.append(f"Design/UX spec mutation test failed: {exc}")

    for problem in problems:
        print("SELF-TEST ERROR:", problem, file=sys.stderr)
    if problems:
        return 1
    print(f"PASS: all {len(app_cases)} App Discovery cases have weak/strong offline sample pairs.")
    print("NOTE: self-test uses hand-written samples, not live model output. It checks assertions, not the skill.")
    return 0


def extract_prompt(response: str) -> str:
    match = re.search(r"```(?:text|markdown|plaintext)?\s*\n(.*?)\n```", response, flags=re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else response.strip()


def evaluate(response: str, checks: list[dict[str, Any]]) -> list[str]:
    text = response.lower()
    failures: list[str] = []
    for check in checks:
        kind = check["type"]
        value = check.get("value")
        passed = True
        if kind == "contains_any":
            passed = any(item.lower() in text for item in value)
        elif kind == "contains_all":
            passed = all(item.lower() in text for item in value)
        elif kind == "not_contains":
            passed = all(item.lower() not in text for item in value)
        elif kind == "max_words":
            passed = len(response.split()) <= value
        elif kind == "regex":
            passed = re.search(value, response, flags=re.IGNORECASE | re.DOTALL) is not None
        elif kind == "not_regex":
            passed = re.search(value, response, flags=re.IGNORECASE | re.DOTALL) is None
        elif kind == "at_least_n_groups":
            covered = sum(any(term.lower() in text for term in group) for group in check["groups"])
            passed = covered >= check["min"]
        elif kind == "max_matches":
            passed = len(re.findall(check["pattern"], response, flags=re.IGNORECASE)) <= value
        if not passed:
            failures.append(check.get("reason", f"Failed check: {kind}"))
    return failures


def run_live(args: argparse.Namespace) -> int:
    cli = shutil.which("claude")
    if not cli:
        print("ERROR: Claude Code CLI not found. Install it and make sure 'claude' is on PATH.", file=sys.stderr)
        return 2
    data = load_cases()
    validate_skill_frontmatter()
    version = subprocess.run([cli, "--version"], capture_output=True, text=True, timeout=30, check=False)
    if version.returncode == 0 and version.stdout.strip():
        print("Claude Code CLI:", version.stdout.strip())
    print("Model:", args.model or "configured CLI default")
    selected = [case for case in data["cases"] if not args.case or case["id"] in args.case]
    unknown = set(args.case) - {case["id"] for case in data["cases"]}
    if unknown:
        print("ERROR: unknown case id(s): " + ", ".join(sorted(unknown)), file=sys.stderr)
        return 2

    passed = 0
    failed = 0
    for case in selected:
        if case.get("invocation", "prompt_only") == "raw":
            prompt = "/prompt-refiner " + case["input"]
        else:
            prompt = "/prompt-refiner Give me the prompt only, do not run it: " + case["input"]
        command = [
            cli, "-p", "--permission-mode", "plan",
            "--output-format", "text", "--no-session-persistence",
        ]
        if args.model:
            command.extend(["--model", args.model])
        command.append(prompt)
        print(f"RUN  {case['id']}")
        try:
            result = subprocess.run(
                command,
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=args.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            failed += 1
            print(f"FAIL {case['id']}: timed out after {args.timeout}s")
            continue
        if result.returncode != 0:
            failed += 1
            detail = (result.stderr or result.stdout).strip()[:1200]
            print(f"FAIL {case['id']}: Claude CLI exited {result.returncode}: {detail}")
            continue
        prompt_output = extract_prompt(result.stdout)
        failures = evaluate(prompt_output, case["checks"])
        if failures:
            failed += 1
            print(f"FAIL {case['id']}: " + "; ".join(failures))
            if args.verbose:
                print("--- model output ---")
                print(result.stdout[:4000])
        else:
            passed += 1
            print(f"PASS {case['id']}")
    print(f"\nResult: {passed} passed, {failed} failed, {len(selected)} total.")
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--validate-only", action="store_true", help="Validate eval JSON and skill frontmatter without calling a model.")
    mode.add_argument("--self-test", action="store_true", help="Check offline weak/strong samples without calling a model.")
    mode.add_argument("--live", action="store_true", help="Run each selected case through the installed Claude Code CLI.")
    parser.add_argument("--case", action="append", default=[], help="Run only this case id. Repeat to select multiple cases.")
    parser.add_argument("--model", help="Optional Claude Code model alias or model id.")
    parser.add_argument("--timeout", type=int, default=180, help="Timeout per case in seconds (default: 180).")
    parser.add_argument("--verbose", action="store_true", help="Print model output for failed cases.")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    if args.self_test:
        try:
            return self_test()
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(f"SELF-TEST ERROR: {exc}", file=sys.stderr)
            return 2
    if args.validate_only:
        try:
            return validate_only()
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"VALIDATION ERROR: {exc}", file=sys.stderr)
            return 2
    return run_live(args)


if __name__ == "__main__":
    raise SystemExit(main())
