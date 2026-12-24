#!/usr/bin/env python3
"""Exercise Bash and PowerShell installers in disposable project folders."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASH_INSTALLER = ROOT / "install-skill.sh"
POWERSHELL_INSTALLER = ROOT / "install-skill.ps1"
SKILLS = {
    "prompt-refiner": "references/PROMPT_FRAMEWORK.md",
    "app-discovery": "references/PALETTE_AND_CONTRAST.md",
}


def verify_install(project: Path, expected: set[str]) -> None:
    skills_root = project / ".claude" / "skills"
    actual = {path.name for path in skills_root.iterdir()} if skills_root.exists() else set()
    if actual != expected:
        raise AssertionError(f"Expected {sorted(expected)}, got {sorted(actual)}")
    for name in expected:
        skill_root = skills_root / name
        if not (skill_root / "SKILL.md").is_file():
            raise AssertionError(f"Missing {name}/SKILL.md")
        reference = skill_root / SKILLS[name]
        if not reference.is_file():
            raise AssertionError(f"Missing {name}/{SKILLS[name]}")
    print(f"PASS: {', '.join(sorted(expected))} installed in a temporary project.")


def run_bash(project: Path, selected: str | None = None) -> None:
    command = ["bash", str(BASH_INSTALLER), "--project", str(project)]
    expected = {"prompt-refiner", "app-discovery"}
    if selected:
        command.extend(["--skill", selected])
        expected = {selected}
    subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True)
    verify_install(project, expected)


def run_powershell(project: Path, executable: str, selected: str | None = None) -> None:
    command = [executable, "-NoLogo", "-NoProfile", "-File", str(POWERSHELL_INSTALLER),
               "-ProjectPath", str(project)]
    expected = {"prompt-refiner", "app-discovery"}
    if selected:
        command.extend(["-Skill", selected])
        expected = {selected}
    subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True)
    verify_install(project, expected)


def main() -> int:
    powershell = shutil.which("pwsh") or shutil.which("powershell")
    require_powershell = "--require-powershell" in sys.argv or os.environ.get("CI") == "true"
    if not powershell and require_powershell:
        raise RuntimeError("PowerShell is required to test install-skill.ps1; install pwsh and rerun.")

    with tempfile.TemporaryDirectory(prefix="claude-bash-all-") as folder:
        run_bash(Path(folder))
    with tempfile.TemporaryDirectory(prefix="claude-bash-app-") as folder:
        run_bash(Path(folder), "app-discovery")
    with tempfile.TemporaryDirectory(prefix="claude-bash-prompt-") as folder:
        run_bash(Path(folder), "prompt-refiner")
    if not powershell:
        print("SKIP: PowerShell not found; install-skill.ps1 was not tested here (CI requires it).")
        print("PASS: Bash installer defaults to both skills and honors each individual skill selection.")
        return 0
    with tempfile.TemporaryDirectory(prefix="claude-pwsh-all-") as folder:
        run_powershell(Path(folder), powershell)
    with tempfile.TemporaryDirectory(prefix="claude-pwsh-app-") as folder:
        run_powershell(Path(folder), powershell, "app-discovery")
    with tempfile.TemporaryDirectory(prefix="claude-pwsh-prompt-") as folder:
        run_powershell(Path(folder), powershell, "prompt-refiner")

    print("PASS: Bash and PowerShell default to both skills and honor each individual skill selection.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
