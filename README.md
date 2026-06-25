<h1 align="center">GitHub Follow Manager</h1>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-3776AB?logo=python&logoColor=white" alt="Python 3.7+">
  <img src="https://img.shields.io/badge/GitHub_API-v3-181717?logo=github&logoColor=white" alt="GitHub API v3">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License MIT">
</p>
<p align="center">
  Two focused CLI scripts for auditing and synchronizing GitHub follow relationships — unfollow non-followers and follow back new followers, with dry-run preview and exclusion lists.
</p>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [CLI Reference](#cli-reference)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

GitHub Follow Manager is a pair of Python scripts that automate follow/unfollow housekeeping via the GitHub REST API. `github_unfollow_nonfollowers.py` removes accounts that don't follow you back; `github_follow_back.py` follows accounts that follow you but whom you don't yet follow. Both scripts share the same safety controls: dry-run mode, per-account exclusion lists, and a configurable inter-request delay to stay within API rate limits.

---

## Features

**Unfollow non-followers (`github_unfollow_nonfollowers.py`)**
- Computes the diff between your following list and your followers list and unfollows the difference
- Excludes specified accounts from being unfollowed
- Dry-run mode prints the target list without making any changes
- Configurable delay between API requests

**Follow back (`github_follow_back.py`)**
- Follows every account that follows you and is not already in your following list
- Excludes specified accounts (e.g. bots, organisations) from being followed
- Dry-run mode prints the target list without making any changes
- Configurable delay between API requests

---

## Requirements

| Requirement | Minimum |
|---|---|
| Python | 3.7 |
| `requests` library | latest |
| GitHub Personal Access Token | `user:follow` scope |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/konradxmalinowski/Github-unfollow.git
cd Github-unfollow
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows (CMD)
.venv\Scripts\activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate a GitHub Personal Access Token

1. Go to **GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)**
2. Click **Generate new token (classic)**
3. Name the token (e.g. `follow-manager`) and select the `user:follow` scope
4. Click **Generate token** and copy the value immediately

### 5. Export the token

```bash
# Linux / macOS
export GITHUB_TOKEN="ghp_..."

# Windows (CMD)
set GITHUB_TOKEN=ghp_...

# Windows (PowerShell)
$env:GITHUB_TOKEN="ghp_..."
```

> The token is never read from any file — only from the `GITHUB_TOKEN` environment variable.

---

## Usage

### Unfollow non-followers

```bash
# Preview — no changes made
python github_unfollow_nonfollowers.py --dry-run

# Execute
python github_unfollow_nonfollowers.py

# Exclude specific accounts
python github_unfollow_nonfollowers.py --exclude torvalds gvanrossum

# Slower pace to avoid rate limiting
python github_unfollow_nonfollowers.py --sleep 1.0
```

### Follow back

```bash
# Preview — no changes made
python github_follow_back.py --dry-run

# Execute
python github_follow_back.py

# Exclude bots and automation accounts
python github_follow_back.py --exclude dependabot github-actions

# Slower pace to avoid rate limiting
python github_follow_back.py --sleep 1.0
```

### Recommended workflow

```bash
# 1. Always preview first
python github_unfollow_nonfollowers.py --dry-run

# 2. If the list looks correct, execute
python github_unfollow_nonfollowers.py

# 3. Follow back new followers, skipping known bots
python github_follow_back.py --exclude dependabot --sleep 0.5
```

---

## CLI Reference

Both scripts share the same flags:

| Option | Type | Default | Description |
|---|---|---|---|
| `--dry-run` | flag | `false` | Print target users without executing any API calls |
| `--exclude` | list | `[]` | Space-separated usernames to skip (leading `@` is stripped) |
| `--sleep` | float | `0.3` | Seconds to wait between consecutive GitHub API requests |

---

## Security

- **Never commit your token** — the scripts read exclusively from the `GITHUB_TOKEN` environment variable; there is no config file to accidentally leak
- `--dry-run` lets you audit every action before it executes
- The default 0.3 s delay keeps request rates well below GitHub's 5 000 req/hour authenticated limit
- All requests use the official GitHub REST API v3 with proper `Authorization` headers

---

## Troubleshooting

**`Missing GITHUB_TOKEN environment variable`**  
The variable is not set in the current shell session. Re-export it and confirm with `echo $GITHUB_TOKEN` (Linux/macOS) or `echo %GITHUB_TOKEN%` (Windows CMD).

**`403 Forbidden`**  
The token is missing the `user:follow` scope or has expired. Generate a new token with the correct scope.

**`Rate limit exceeded`**  
Increase the delay between requests (`--sleep 1.0`) or wait up to one hour for the rate-limit window to reset. The scripts handle API pagination automatically, so large following lists produce many requests.

---

## Project Structure

```
Github-unfollow/
├── github_unfollow_nonfollowers.py   # Unfollow users who don't follow back
├── github_follow_back.py             # Follow users who follow you
└── requirements.txt                  # Python dependencies (requests)
```

---

## Contributing

Pull requests are welcome. For significant changes, open an issue first to discuss the approach.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-change`
3. Commit your changes: `git commit -m "Add my change"`
4. Push the branch: `git push origin feature/my-change`
5. Open a Pull Request

---

## License

MIT — see [`LICENSE`](LICENSE) for the full text.

> Use responsibly and in accordance with [GitHub's Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service). The author is not liable for misuse or account actions taken by GitHub as a result of automated follow/unfollow activity.

---

**Author:** [Konrad Malinowski](https://github.com/konradxmalinowski)
