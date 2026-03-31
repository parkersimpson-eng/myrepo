#!/usr/bin/env bash
# setup_env.sh
# Configures environment variables using full absolute paths.
# Usage: source ./setup_env.sh

set -euo pipefail

# Resolve the absolute path of the project root (directory containing this script)
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

export PROJECT_ROOT

# Bin / executables
export BIN_DIR="${PROJECT_ROOT}/bin"
export SCRIPTS_DIR="${PROJECT_ROOT}/scripts"

# Data directories
export DATA_DIR="${PROJECT_ROOT}/data"
export LOGS_DIR="${PROJECT_ROOT}/logs"
export TMP_DIR="${PROJECT_ROOT}/tmp"

# Config
export CONFIG_DIR="${PROJECT_ROOT}/config"
export ENV_FILE="${PROJECT_ROOT}/.env"

# Prepend project bin to PATH so local executables take precedence
export PATH="${BIN_DIR}:${SCRIPTS_DIR}:${PATH}"

# Load .env if it exists
if [[ -f "${ENV_FILE}" ]]; then
    # Export non-comment, non-empty lines from .env
    set -a
    # shellcheck disable=SC1090
    source "${ENV_FILE}"
    set +a
    echo "Loaded environment from ${ENV_FILE}"
fi

echo "Environment configured."
echo "  PROJECT_ROOT : ${PROJECT_ROOT}"
echo "  BIN_DIR      : ${BIN_DIR}"
echo "  DATA_DIR     : ${DATA_DIR}"
echo "  LOGS_DIR     : ${LOGS_DIR}"
echo "  CONFIG_DIR   : ${CONFIG_DIR}"
