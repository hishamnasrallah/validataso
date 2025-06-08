#!/bin/bash
# UV convenience script for SurveyChat project
# Usage: ./uv-run.sh [project] [command]
# Projects: main, reflex, e2e
# Commands: sync, add [package], remove [package], run [script]

set -e

PROJECT=${1:-main}
COMMAND=${2:-sync}

case $PROJECT in
    "main")
        cd "$(dirname "$0")"
        ;;
    "reflex")
        cd "$(dirname "$0")/reflex"
        ;;
    "e2e")
        cd "$(dirname "$0")/tests/e2e"
        ;;
    *)
        echo "Unknown project: $PROJECT"
        echo "Available projects: main, reflex, e2e"
        exit 1
        ;;
esac

echo "Running uv $COMMAND in $PROJECT project ($(pwd))"

case $COMMAND in
    "sync")
        ~/.local/bin/uv sync
        ;;
    "add")
        if [ -z "$3" ]; then
            echo "Usage: ./uv-run.sh $PROJECT add <package>"
            exit 1
        fi
        ~/.local/bin/uv add "$3"
        ;;
    "remove")
        if [ -z "$3" ]; then
            echo "Usage: ./uv-run.sh $PROJECT remove <package>"
            exit 1
        fi
        ~/.local/bin/uv remove "$3"
        ;;
    "run")
        shift 2  # Remove project and "run" from arguments
        ~/.local/bin/uv run "$@"
        ;;
    "lock")
        ~/.local/bin/uv lock
        ;;
    "export")
        ~/.local/bin/uv export --format requirements-txt > requirements.txt
        echo "Exported requirements to requirements.txt (for compatibility)"
        ;;
    *)
        echo "Unknown command: $COMMAND"
        echo "Available commands: sync, add, remove, run, lock, export"
        exit 1
        ;;
esac

echo "✅ Command completed successfully" 