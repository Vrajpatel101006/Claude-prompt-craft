#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Install the Prompt Refiner Claude Code skill.

Usage:
  bash install-skill.sh --global
  bash install-skill.sh --project /absolute/or/relative/project/path

Options:
  --global              Install for the current user (~/.claude/skills/).
  --project <path>      Install in <path>/.claude/skills/.
  -h, --help            Show this help.
USAGE
}

MODE=""
PROJECT_PATH=""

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

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$SCRIPT_DIR/.claude/skills/prompt-refiner"

if [[ ! -d "$SOURCE" || ! -f "$SOURCE/SKILL.md" ]]; then
  echo "Skill source not found: $SOURCE" >&2
  exit 1
fi

if [[ "$MODE" == "global" ]]; then
  DESTINATION="$HOME/.claude/skills/prompt-refiner"
else
  if [[ ! -d "$PROJECT_PATH" ]]; then
    echo "Project directory does not exist: $PROJECT_PATH" >&2
    exit 1
  fi
  PROJECT_PATH="$(cd -- "$PROJECT_PATH" && pwd)"
  DESTINATION="$PROJECT_PATH/.claude/skills/prompt-refiner"
fi

mkdir -p "$DESTINATION"
cp -a "$SOURCE/." "$DESTINATION/"

echo "Installed /prompt-refiner to: $DESTINATION"
echo "Start or refresh Claude Code, then run: /prompt-refiner <your request>"
