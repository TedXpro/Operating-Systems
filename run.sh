#!/usr/bin/env bash
set -e

# Prevent Git Bash (MSYS2) from rewriting Linux container paths like /workspace
export MSYS_NO_PATHCONV=1
export MSYS2_ARG_CONV_EXCL="*"

IMAGE="python:3.12-slim"

if ! docker info >/dev/null 2>&1; then
    echo "Docker Desktop is not running. Please open Docker Desktop first, then try again."
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_WIN="$(cd "$SCRIPT_DIR" && pwd -W)"
CUR_DIR="$(pwd)"

if [ "$CUR_DIR" = "$SCRIPT_DIR" ] || [[ "$CUR_DIR" == "$SCRIPT_DIR"/* ]]; then
    REL_PATH="${CUR_DIR#"$SCRIPT_DIR"}"
    WORKDIR="/workspace${REL_PATH}"
    MOUNT_WIN="$ROOT_WIN"
else
    MOUNT_WIN="$(pwd -W)"
    WORKDIR="/workspace"
fi

# Use --init so Python runs as PID >= 2 (PID 1 ignores SIGKILL in Linux containers)
DOCKER_FLAGS=(--rm --init -i)
if [ -t 0 ] && [ -t 1 ]; then
    DOCKER_FLAGS+=(-t)
fi

if [ $# -eq 0 ]; then
    exec docker run "${DOCKER_FLAGS[@]}" -v "${MOUNT_WIN}:/workspace" -w "$WORKDIR" "$IMAGE" bash
else
    exec docker run "${DOCKER_FLAGS[@]}" -v "${MOUNT_WIN}:/workspace" -w "$WORKDIR" "$IMAGE" python -u "$@"
fi
