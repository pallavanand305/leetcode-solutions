# LeetCode Solutions

A repository for storing LeetCode solutions and a Python sync script that fetches accepted submissions from LeetCode.

## What it does

- `sync_leetcode.py` fetches accepted LeetCode submissions (via LeetCode GraphQL/REST endpoints) for a configured username.
- Saves solution files under `solutions/<language>/` with a generated filename (`0001-two-sum.py` style).
- Maintains `sync_index.json` to avoid reprocessing seen submissions.
- Regenerates `README.md` with a solutions table and counts by difficulty/language.

The repository also includes a GitHub Actions workflow (`.github/workflows/`) to run the sync on a schedule/manual trigger (see workflow file).

## Tech stack

- Python (standard library)
- GitHub Actions (workflow in `.github/workflows`)

## Setup

### Prerequisites

- Python 3.x

### Configure

The sync script reads environment variables:

- `LEETCODE_USERNAME` (defaults to `KhruMSW2fR`)
- `LEETCODE_SESSION` (required for authenticated submission detail/code fetch paths)
- `LEETCODE_CSRF_TOKEN` (optional, but recommended when using session auth)
- `LEETCODE_LIMIT` (optional, default `50`)

For GitHub Actions, configure repository secrets (as referenced by the script/README instructions in repo):
- `LEETCODE_SESSION`
- `LEETCODE_CSRF_TOKEN` (optional)

## Run

Run locally:

```bash
python sync_leetcode.py
```

On Windows PowerShell (example):

```powershell
$env:LEETCODE_USERNAME="your_username"
$env:LEETCODE_SESSION="your_leetcode_session_cookie"
python sync_leetcode.py
```

## Usage example

After running the script, new/updated solutions are written to `solutions/` and `README.md`/`sync_index.json` are updated.

```bash
python sync_leetcode.py
git status
```

## Notes

- This repo is primarily an automation + archive of solutions; solution content depends on LeetCode account data accessible to the provided session.
