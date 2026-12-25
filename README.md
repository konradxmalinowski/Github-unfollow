# GitHub Follow Manager

Two command-line scripts for tidying up a GitHub account:

- `github_unfollow_nonfollowers.py` unfollows accounts that do not follow you back
- `github_follow_back.py` follows accounts that follow you

Both can print the list of accounts first and change nothing.

## Setup

You need Python 3.7 or newer and a GitHub [personal access token](https://github.com/settings/tokens) (classic) with the `user:follow` scope.

```bash
git clone https://github.com/konradxmalinowski/Github-unfollow.git
cd Github-unfollow
pip install -r requirements.txt
export GITHUB_TOKEN="your token"
```

In PowerShell the last line is `$env:GITHUB_TOKEN="your token"`. The scripts read the token only from this variable and never save it.

## Usage

Check the list first, then run the same command without `--dry-run`:

```bash
python github_unfollow_nonfollowers.py --dry-run
python github_unfollow_nonfollowers.py --exclude torvalds gvanrossum
python github_follow_back.py --dry-run
```

| Option | Default | What it does |
|---|---|---|
| `--dry-run` | off | prints the accounts and changes nothing |
| `--exclude` | none | usernames to skip, separated by spaces |
| `--sleep` | `0.3` | seconds to wait between changes |

## When something fails

| Message | Cause |
|---|---|
| `Missing GITHUB_TOKEN environment variable` | the variable is not set in this terminal |
| `403` | the token has expired, lacks `user:follow`, or you reached the rate limit; try a larger `--sleep` |

GitHub limits automated following in its [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies), so use this on your own account and in small batches.

## License

[MIT](LICENSE)
