#!/bin/bash
set -e

# Helper to load env vars

# Prevent direct execution
[[ "${BASH_SOURCE[0]}" != "$0" ]] || {
    echo "This file must be sourced, not executed"
    exit 1
}

SCRIPT_PATH="$(realpath "${BASH_SOURCE[0]}")"
SCRIPT_DIR="$(dirname "$SCRIPT_PATH")"
ROOT_DIR="$(realpath "$SCRIPT_DIR/..")" # script is in /bin, so root directory is the parent => /..
ENV_FILE="$ROOT_DIR/.env"

# Load config
if [ -f "$ENV_FILE" ]; then
    source "$ENV_FILE"
else
    echo "ERROR: .env file not found"
    exit 1
fi

# Test if required vars are defined in .env
ERR_ENV_MSG="missing value in .env"

: "${CONTAINER_RUNTIME:?$ERR_ENV_MSG}"
: "${IMAGE_NAME:?$ERR_ENV_MSG}"
