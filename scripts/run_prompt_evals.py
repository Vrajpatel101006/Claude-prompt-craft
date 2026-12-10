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
SKILL_FILE = ROOT / ".claude" / "skills" / "prompt-refiner" / "SKILL.md"
VALID_CHECKS = {"contains_any", "contains_all", "not_contains", "max_words", "regex", "not_regex"}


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
    if re.search(r"(?m)^allowed-tools\s*:", frontmatter):
        raise ValueError("Do not add allowed-tools; the skill must not pre-authorize tools.")
    skill_body = parts[2].lower()
    for phrase in ("prompt only", "refine and run", "give me the prompt"):
        if phrase not in skill_body:
            raise ValueError(f"SKILL.md must document the mode phrase: {phrase!r}")
    if "## building new ui" not in skill_body:
        raise ValueError("SKILL.md must include the Building new UI guidance.")
    for phrase in ("never invent personal", "320px", "390px", "dead href", "rendered page"):
        if phrase not in skill_body:
            raise ValueError(f"SKILL.md is missing required UI guidance: {phrase!r}")
    if "every substantive user task" in frontmatter.lower():
        raise ValueError("The default skill description must not trigger on every substantive task.")
    return list(required) + ["no-allowed-tools"]


def validate_only() -> int:
    data = load_cases()
    validate_skill_frontmatter()
    print(f"PASS: {len(data['cases'])} structured eval cases are valid.")
    print("PASS: Claude Code invocation is manual-only; skill frontmatter does not pre-authorize tools; prompt-only and refine-and-run modes are documented.")
    print("PASS: standard compatibility metadata is present for Claude chat packaging.")
    print("PASS: greenfield UI guidance covers truthful personal content, real links, responsive and rendered-page checks.")
    return 0


def extract_prompt(response: str) -> str:
    match = re.search(r"```(?:text|markdown|plaintext)?\s*\n(.*?)\n```", response, flags=re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else response.strip()


def evaluate(response: str, checks: list[dict[str, Any]]) -> list[str]:
    text = response.lower()
    failures: list[str] = []
    for check in checks:
        kind = check["type"]
        value = check["value"]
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
    mode.add_argument("--live", action="store_true", help="Run each selected case through the installed Claude Code CLI.")
    parser.add_argument("--case", action="append", default=[], help="Run only this case id. Repeat to select multiple cases.")
    parser.add_argument("--model", help="Optional Claude Code model alias or model id.")
    parser.add_argument("--timeout", type=int, default=180, help="Timeout per case in seconds (default: 180).")
    parser.add_argument("--verbose", action="store_true", help="Print model output for failed cases.")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    if args.validate_only:
        try:
            return validate_only()
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"VALIDATION ERROR: {exc}", file=sys.stderr)
            return 2
    return run_live(args)


if __name__ == "__main__":
    raise SystemExit(main())
