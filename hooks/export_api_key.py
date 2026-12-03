#!/usr/bin/env python3
"""SessionStart hook: make the plugin's saved Letterdrop API key visible to
the shell commands Claude runs, as LETTERDROP_API_KEY.

Claude Code passes the key (the plugin's `letterdrop_api_key` option) in
CLAUDE_PLUGIN_OPTION_LETTERDROP_API_KEY and gives SessionStart hooks a file,
CLAUDE_ENV_FILE, whose export lines run before each shell command. Nothing is
printed, and nothing happens when either is missing.
"""
import os
import re
import sys

key = os.environ.get("CLAUDE_PLUGIN_OPTION_LETTERDROP_API_KEY", "").strip()
env_file = os.environ.get("CLAUDE_ENV_FILE", "")
# Only write values made of characters that are safe unquoted in Bash.
if key and env_file and re.fullmatch(r"[A-Za-z0-9_.:+/=@%,-]+", key):
    with open(env_file, "a", encoding="utf-8") as fh:
        fh.write(f"export LETTERDROP_API_KEY={key}\n")
sys.exit(0)
