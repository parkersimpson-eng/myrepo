"""config.py

Loads environment variables and exposes full-path constants for use in Python.
All path values are resolved to absolute paths at import time.
"""

import os
from pathlib import Path

# Project root is the directory containing this file
PROJECT_ROOT = Path(__file__).resolve().parent

def _abs(env_var: str, default: Path) -> Path:
    """Return the env var value as an absolute Path, or the default."""
    val = os.environ.get(env_var)
    if val:
        return Path(val).resolve()
    return default

# ── Directory paths ─────────────────────────────────────────────────────────

BIN_DIR     = _abs("BIN_DIR",     PROJECT_ROOT / "bin")
SCRIPTS_DIR = _abs("SCRIPTS_DIR", PROJECT_ROOT / "scripts")
DATA_DIR    = _abs("DATA_DIR",    PROJECT_ROOT / "data")
LOGS_DIR    = _abs("LOGS_DIR",    PROJECT_ROOT / "logs")
TMP_DIR     = _abs("TMP_DIR",     PROJECT_ROOT / "tmp")
CONFIG_DIR  = _abs("CONFIG_DIR",  PROJECT_ROOT / "config")

# ── Runtime binary paths ─────────────────────────────────────────────────────

import shutil

def _which(env_var: str, binary: str) -> str:
    """Return full path to a binary: env var > PATH lookup > empty string."""
    from_env = os.environ.get(env_var)
    if from_env:
        return str(Path(from_env).resolve())
    found = shutil.which(binary)
    return found or ""

PYTHON_BIN = _which("PYTHON_BIN", "python3")
NODE_BIN   = _which("NODE_BIN",   "node")

# ── Application settings ─────────────────────────────────────────────────────

APP_ENV  = os.environ.get("APP_ENV",  "development")
APP_PORT = int(os.environ.get("APP_PORT", "8080"))

# ── Database ─────────────────────────────────────────────────────────────────

DB_HOST     = os.environ.get("DB_HOST",     "localhost")
DB_PORT     = int(os.environ.get("DB_PORT", "5432"))
DB_NAME     = os.environ.get("DB_NAME",     "mydb")
DB_USER     = os.environ.get("DB_USER",     "myuser")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")

# ── Analytics / SEO ──────────────────────────────────────────────────────────

GTM_CONTAINER_ID      = os.environ.get("GTM_CONTAINER_ID",      "")
GSC_VERIFICATION_TOKEN = os.environ.get("GSC_VERIFICATION_TOKEN", "")

# ── TLS / key file paths ─────────────────────────────────────────────────────

SSL_CERT_PATH = os.environ.get("SSL_CERT_PATH", "")
SSL_KEY_PATH  = os.environ.get("SSL_KEY_PATH",  "")
SSH_KEY_PATH  = os.environ.get("SSH_KEY_PATH",  "")
