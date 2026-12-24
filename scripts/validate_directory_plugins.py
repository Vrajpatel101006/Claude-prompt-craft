#!/usr/bin/env python3
"""Validate Claude Prompt Craft directory plugin bundles and mirrored skills."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGO = ROOT / "assets" / "brand" / "claude-prompt-craft-logo.svg"
PLUGINS = {
    "app-discovery": {
        "path": ROOT / "plugins" / "app-discovery",
        "source": ROOT / ".claude" / "skills" / "app-discovery",
        "skill": "app-discovery",
        "name": "prompt-craft-app-discovery",
        "eval_cases": ("task-manager-quality-first", "existing-project-build-error-no-trigger"),
    },
    "prompt-refiner": {
        "path": ROOT / "plugins" / "prompt-refiner",
        "source": ROOT / ".claude" / "skills" / "prompt-refiner",
        "skill": "prompt-refiner",
        "name": "prompt-craft-prompt-refiner",
        "eval_cases": ("explicit-refinement", "ordinary-task-no-trigger"),
    },
}


def fail(message: str) -> None:
    raise ValueError(message)


def cross_surface_skill(source: str) -> str:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?", source, flags=re.DOTALL)
    if not match:
        fail("Source SKILL.md has no closed YAML frontmatter.")
    kept = [
        line for line in match.group(1).splitlines()
        if not re.match(r"^(user-invocable|disable-model-invocation):", line)
    ]
    frontmatter = "\n".join(kept)
    return "---\n" + frontmatter + "\n---\n" + source[match.end():]


def word_count(markdown: str) -> int:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", markdown)
    text = re.sub(r"<[^>]+>", " ", text)
    return len(re.findall(r"[A-Za-z0-9_'-]+", text))


def validate_plugin(key: str, config: dict) -> list[str]:
    plugin_root: Path = config["path"]
    source_root: Path = config["source"]
    manifest = json.loads(
        (plugin_root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    required = (
        "name", "displayName", "version", "description", "author",
        "license", "icon", "documentationUrl", "supportUrl", "keywords",
    )
    for field in required:
        if not manifest.get(field):
            fail(key + ": plugin.json is missing " + repr(field) + ".")
    if manifest.get("name") != config["name"]:
        fail(key + ": unexpected plugin name.")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        fail(key + ": plugin version must use semantic x.y.z format.")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", manifest["name"]):
        fail(key + ": plugin name must be lowercase kebab-case.")
    if "claude" in manifest["name"] or "anthropic" in manifest["name"]:
        fail(key + ": plugin identifier must not impersonate Anthropic.")
    if manifest["author"].get("name") != "Vraj Patel":
        fail(key + ": publisher name does not match repository owner.")
    if manifest["license"] != "MIT":
        fail(key + ": expected MIT license metadata.")
    if not isinstance(manifest["keywords"], list) or len(manifest["keywords"]) < 5:
        fail(key + ": add at least five searchable keywords.")

    icon_value = manifest["icon"]
    if not icon_value.startswith("./"):
        fail(key + ": icon must be a relative path inside the plugin.")
    icon_path = (plugin_root / icon_value[2:]).resolve()
    if plugin_root.resolve() not in icon_path.parents or not icon_path.is_file():
        fail(key + ": icon path is missing or escapes plugin folder.")
    if icon_path.read_text(encoding="utf-8") != LOGO.read_text(encoding="utf-8"):
        fail(key + ": plugin icon does not match shared brand logo.")

    readme = (plugin_root / "README.md").read_text(encoding="utf-8")
    if icon_value not in readme:
        fail(key + ": README must embed the plugin icon.")
    if word_count(readme) < 40:
        fail(key + ": README must contain at least 40 words.")
    if key == "app-discovery":
        for phrase in ("Caveman", "RTK", "never installs or enables them automatically"):
            if phrase not in readme:
                fail("app-discovery: README must disclose optional third-party tools and their opt-in behavior.")
    if key == "prompt-refiner":
        for phrase in ("explicit requests", "ordinary email request"):
            if phrase not in readme:
                fail("prompt-refiner: README must explain explicit-only intent and its no-trigger eval.")

    skill_root = plugin_root / "skills" / config["skill"]
    if not (skill_root / "SKILL.md").is_file():
        fail(key + ": missing skill entry point.")
    expected_skill = cross_surface_skill((source_root / "SKILL.md").read_text(encoding="utf-8"))
    actual_skill = (skill_root / "SKILL.md").read_text(encoding="utf-8")
    if actual_skill != expected_skill:
        fail(key + ": packaged skill differs from source after frontmatter normalization.")

    source_refs = source_root / "references"
    packaged_refs = skill_root / "references"
    expected_names = sorted(path.name for path in source_refs.glob("*.md"))
    actual_names = sorted(path.name for path in packaged_refs.glob("*.md"))
    if expected_names != actual_names:
        fail(key + ": packaged reference filenames differ from source.")
    for name in expected_names:
        if (source_refs / name).read_text(encoding="utf-8") != (packaged_refs / name).read_text(encoding="utf-8"):
            fail(key + ": packaged reference differs from source: " + name)

    eval_root = plugin_root / "evals"
    for case_name in config["eval_cases"]:
        case_root = eval_root / case_name
        if not (case_root / "prompt.md").is_file():
            fail(key + ": missing eval prompt for " + case_name + ".")
        grader_files = list((case_root / "graders").glob("*.md"))
        if not grader_files:
            fail(key + ": eval case has no graders: " + case_name + ".")

    return [
        "PASS: " + key + " manifest, README, icon, skill, "
        + str(len(expected_names)) + " references and "
        + str(len(config["eval_cases"])) + " eval cases."
    ]


def main() -> int:
    try:
        if not LOGO.is_file():
            fail("Missing shared brand logo.")
        names = set()
        versions = set()
        results = []
        for key, config in PLUGINS.items():
            results.extend(validate_plugin(key, config))
            manifest = json.loads(
                (config["path"] / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
            )
            if manifest["name"] in names:
                fail("Plugin names must be unique.")
            names.add(manifest["name"])
            versions.add(manifest["version"])
        if len(versions) != 1:
            fail("Both plugin bundles must share the same release version.")
        root_logo = LOGO.read_text(encoding="utf-8")
        for config in PLUGINS.values():
            copy = config["path"] / "assets" / "claude-prompt-craft-logo.svg"
            if copy.read_text(encoding="utf-8") != root_logo:
                fail("Both plugin bundles must ship identical copies of the shared logo.")
        for result in results:
            print(result)
        print("PASS: both plugin eval suites include their required prompts and graders.")
        print("PASS: both plugin manifests share release version " + next(iter(versions)) + ".")
        print("PASS: two separately named plugin bundles share one brand identity.")
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
