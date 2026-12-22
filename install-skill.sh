#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Install Claude Code skills (both by default).

Usage:
  bash install-skill.sh --global [--skill all|prompt-refiner|app-discovery]
  bash install-skill.sh --project <path> [--skill all|prompt-refiner|app-discovery]

Options:
  --global              Install for the current user (~/.claude/skills/).
  --project <path>      Install in <path>/.claude/skills/.
  --skill <name>        Select all (default), prompt-refiner, or app-discovery.
  -h, --help            Show this help.
USAGE
}

MODE=""
PROJECT_PATH=""
SKILL="all"
SKILL_SET=0

while (($#)); do
  case "$1" in
    --global)
      [[ -z "$MODE" ]] || { echo "Choose only one install mode." >&2; exit 2; }
      MODE="global"
      shift
      ;;
    --project)
      [[ -z "$MODE" ]] || { echo "Choose only one install mode." >&2; exit 2; }
      [[ $# -ge 2 && -n "$2" ]] || { echo "--project requires a path." >&2; exit 2; }
      MODE="project"
      PROJECT_PATH="$2"
      shift 2
      ;;
    --skill)
      [[ "$SKILL_SET" -eq 0 ]] || { echo "Use --skill only once." >&2; exit 2; }
      [[ $# -ge 2 && -n "$2" ]] || { echo "--skill requires a name." >&2; exit 2; }
      SKILL="$2"
      SKILL_SET=1
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$MODE" ]]; then
  echo "Choose --global or --project <path>." >&2
  usage >&2
  exit 2
fi

case "$SKILL" in
  all) SKILLS=(prompt-refiner app-discovery) ;;
  prompt-refiner|app-discovery) SKILLS=("$SKILL") ;;
  *) echo "Invalid --skill value: $SKILL" >&2; usage >&2; exit 2 ;;
esac

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ "$MODE" == "global" ]]; then
  SKILLS_ROOT="$HOME/.claude/skills"
else
  if [[ ! -d "$PROJECT_PATH" ]]; then
    echo "Project directory does not exist: $PROJECT_PATH" >&2
    exit 1
  fi
  PROJECT_PATH="$(cd -- "$PROJECT_PATH" && pwd)"
  SKILLS_ROOT="$PROJECT_PATH/.claude/skills"
fi

for skill in "${SKILLS[@]}"; do
  SOURCE="$SCRIPT_DIR/.claude/skills/$skill"
  if [[ ! -d "$SOURCE" || ! -f "$SOURCE/SKILL.md" ]]; then
    echo "Skill source not found: $SOURCE" >&2
    exit 1
  fi
  DESTINATION="$SKILLS_ROOT/$skill"
  mkdir -p "$DESTINATION"
  cp -a "$SOURCE/." "$DESTINATION/"
  echo "Installed /$skill to: $DESTINATION"
done

echo "Start or refresh Claude Code to use the installed skill(s)."
