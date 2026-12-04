#!/usr/bin/env python3
"""Small, dependency-free client for the Letterdrop API.

API docs: https://docs.letterdrop.com/introduction

Usage:
  letterdrop_api.py check
  letterdrop_api.py save-key                 # reads the key from stdin
  letterdrop_api.py forget-key
  letterdrop_api.py get PATH [name=value ...] [--all] [--max-rows N] [--out FILE]

Examples:
  letterdrop_api.py get /accounts account_priority=High account_priority=Medium \
      crm_is_customer=false outreach_status=not_reached_out \
      include=contacts,buying_committee page_size=100 --all --max-rows 300 \
      --out /tmp/accounts.json
  letterdrop_api.py get /accounts/lookup domain=acme.com
  letterdrop_api.py get /buyer-filters

Repeat a name=value pair to send a list ("account_priority=High
account_priority=Medium"); never comma-join list values. Brackets work as
written: filter[account_signal_is_historic]=false.

The key comes from $LETTERDROP_API_KEY, else from the key file
($LETTERDROP_API_KEY_FILE, default ~/.config/letterdrop/api_key). It is
never printed.

Exit codes: 0 ok, 2 no key, 3 key rejected, 4 API unreachable from this
machine, 5 request rejected or other API error (the error body is printed).
"""

import json
import os
import stat
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = os.environ.get("LETTERDROP_API_BASE", "https://api.letterdrop.com/api/v2").rstrip("/")
KEY_FILE = Path(os.environ.get("LETTERDROP_API_KEY_FILE", "~/.config/letterdrop/api_key")).expanduser()
USER_AGENT = "letterdrop-outreach-plugin/0.2"
TIMEOUT_SECONDS = 60

EXIT_NO_KEY, EXIT_BAD_KEY, EXIT_UNREACHABLE, EXIT_API_ERROR = 2, 3, 4, 5


class ApiError(Exception):
    def __init__(self, exit_code, message):
        super().__init__(message)
        self.exit_code = exit_code


def load_key():
    key = os.environ.get("LETTERDROP_API_KEY", "").strip()
    if key:
        return key
    try:
        return KEY_FILE.read_text(encoding="utf-8").strip() or None
    except (FileNotFoundError, PermissionError, IsADirectoryError):
        return None


def request(path, params, key):
    """GET one page. Retries rate limits and server errors."""
    if not path.startswith("/"):
        path = "/" + path
    query = urllib.parse.urlencode(params, doseq=True)
    url = f"{API_BASE}{path}" + (f"?{query}" if query else "")
    headers = {"api-key": key, "Accept": "application/json", "User-Agent": USER_AGENT}
    attempts_429, attempts_5xx = 0, 0
    while True:
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            body = err.read().decode("utf-8", "replace")
            if err.code == 429 and attempts_429 < 5:
                attempts_429 += 1
                wait = err.headers.get("Retry-After") or "5"
                time.sleep(min(max(float(wait), 1.0), 60.0))
                continue
            if err.code >= 500 and attempts_5xx < 3:
                attempts_5xx += 1
                time.sleep(2 ** attempts_5xx)
                continue
            if err.code in (401, 403):
                raise ApiError(EXIT_BAD_KEY, f"Letterdrop rejected the API key ({err.code}).")
            raise ApiError(EXIT_API_ERROR, f"Letterdrop API error {err.code}: {body[:2000]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as err:
            if attempts_5xx < 2:
                attempts_5xx += 1
                time.sleep(2)
                continue
            raise ApiError(EXIT_UNREACHABLE, f"Could not reach the Letterdrop API from this machine: {err}")


def row_list_key(data):
    """List endpoints wrap their rows: {"data": {"accounts": [...]}}. Return that key."""
    if isinstance(data, dict):
        lists = [k for k, v in data.items() if isinstance(v, list)]
        if len(lists) == 1:
            return lists[0]
    return None


def get(path, params, key, follow=False, max_rows=None):
    """GET a path; with follow=True, page through next_cursor and merge the rows."""
    first = request(path, params, key)
    data = first.get("data")
    list_key = row_list_key(data)
    if not follow or "pagination" not in first or list_key is None:
        return first
    rows = list(data[list_key])
    pagination = first.get("pagination") or {}
    keep = [(k, v) for k, v in params if k in ("page_size", "fields")]
    while pagination.get("has_more") and pagination.get("next_cursor"):
        if max_rows is not None and len(rows) >= max_rows:
            break
        page = request(path, [("cursor", pagination["next_cursor"])] + keep, key)
        rows.extend((page.get("data") or {}).get(list_key) or [])
        pagination = page.get("pagination") or {}
    if max_rows is not None:
        rows = rows[:max_rows]
    total = (first.get("pagination") or {}).get("total")
    return {
        "data": {list_key: rows},
        "meta": first.get("meta"),
        "pagination": {
            "total": total,
            "fetched": len(rows),
            "has_more": bool(pagination.get("has_more")) or (total is not None and len(rows) < total),
        },
    }


def parse_get_args(argv):
    if not argv:
        raise SystemExit("usage: letterdrop_api.py get PATH [name=value ...] [--all] [--max-rows N] [--out FILE]")
    path, rest = argv[0], argv[1:]
    params, follow, max_rows, out = [], False, None, None
    i = 0
    while i < len(rest):
        arg = rest[i]
        if arg == "--all":
            follow = True
        elif arg == "--max-rows":
            i += 1
            max_rows = int(rest[i])
        elif arg == "--out":
            i += 1
            out = rest[i]
        elif "=" in arg:
            name, value = arg.split("=", 1)
            params.append((name, value))
        else:
            raise SystemExit(f"Unrecognized argument: {arg!r} (expected name=value, --all, --max-rows N or --out FILE)")
        i += 1
    return path, params, follow, max_rows, out


def cmd_get(argv):
    key = load_key()
    if not key:
        raise ApiError(EXIT_NO_KEY, "NO_KEY: no Letterdrop API key is set up on this machine.")
    path, params, follow, max_rows, out = parse_get_args(argv)
    result = get(path, params, key, follow=follow, max_rows=max_rows)
    text = json.dumps(result, ensure_ascii=False)
    if out:
        Path(out).expanduser().write_text(text, encoding="utf-8")
        data = result.get("data")
        list_key = row_list_key(data) if "pagination" in result else None
        if list_key:
            total = (result.get("pagination") or {}).get("total")
            print(f"Wrote {len(data[list_key])} rows (data.{list_key}; total matching: {total}) to {out}")
        else:
            print(f"Wrote the response to {out}")
    else:
        print(text)


def describe_workspace(key):
    """A cheap read that confirms the key and names the vendors in the workspace's category."""
    try:
        result = request("/vendors", [], key)
    except ApiError as err:
        # An API without /vendors (before GET-10973) still serves the same list
        # as /tracked-competitors.
        if "error 404" not in str(err):
            raise
        result = request("/tracked-competitors", [], key)
    data = result.get("data") or {}
    rows = (data.get("vendors") or data.get("tracked_competitors") or []) if isinstance(data, dict) else data
    names = [c.get("vendor_name") or c.get("competitor_name") for c in rows if isinstance(c, dict)]
    return [name for name in names if name]


def cmd_check(_argv):
    key = load_key()
    if not key:
        raise ApiError(EXIT_NO_KEY, "NO_KEY: no Letterdrop API key is set up on this machine.")
    names = describe_workspace(key)
    source = "environment" if os.environ.get("LETTERDROP_API_KEY", "").strip() else "key file"
    print(f"OK: the key ({source}) works. This workspace tracks {len(names)} competitors: {', '.join(names) or 'none yet'}")


def cmd_save_key(_argv):
    key = sys.stdin.read().strip()
    if not key or any(ch.isspace() for ch in key):
        raise ApiError(EXIT_BAD_KEY, "That doesn't look like a Letterdrop API key (it was empty or had spaces).")
    names = describe_workspace(key)  # validates before saving
    KEY_FILE.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(KEY_FILE.parent, stat.S_IRWXU)
    fd = os.open(KEY_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(key + "\n")
    os.chmod(KEY_FILE, stat.S_IRUSR | stat.S_IWUSR)
    print(f"Saved. This workspace tracks {len(names)} competitors: {', '.join(names) or 'none yet'}")


def cmd_forget_key(_argv):
    try:
        KEY_FILE.unlink()
        print("Removed the saved Letterdrop API key from this machine.")
    except FileNotFoundError:
        print("No saved Letterdrop API key on this machine.")


COMMANDS = {"get": cmd_get, "check": cmd_check, "save-key": cmd_save_key, "forget-key": cmd_forget_key}


def main(argv):
    if not argv or argv[0] not in COMMANDS:
        print(__doc__)
        return 1
    try:
        COMMANDS[argv[0]](argv[1:])
        return 0
    except ApiError as err:
        print(str(err), file=sys.stderr)
        return err.exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
