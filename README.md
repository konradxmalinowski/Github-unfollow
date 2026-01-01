# GitHub Follow Manager

Automated GitHub follower management - tool for synchronizing followers and following.

## Description

GitHub Follow Manager is a set of Python tools that allow for automatic management of follow/unfollow relationships on GitHub. The project contains two main scripts that help keep your followed accounts organized.

## Features

### 1. Unfollow Non-Followers (`github_unfollow_nonfollowers.py`)
- Automatically unfollows users who don't follow you back
- Ability to exclude specific accounts from the unfollow process
- Dry-run mode to preview changes without executing them
- Configurable delay between requests

### 2. Follow Back (`github_follow_back.py`)
- Automatically follows users who follow you
- Ability to exclude specific accounts from the follow process
- Dry-run mode to preview changes without executing them
- Configurable delay between requests

## Requirements

- Python 3.7+
- `requests` library
- GitHub Personal Access Token (PAT) with `user:follow` permission

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Github-unfollow.git
cd Github-unfollow
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate  # Windows
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

### Generating GitHub Personal Access Token

1. Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Give the token a name (e.g., "Follow Manager")
4. Select the permission: `user:follow`
5. Click "Generate token"
6. Copy the generated token

### Setting up the token

Set the token as an environment variable:

**Linux/Mac:**
```bash
export GITHUB_TOKEN="your_token_here"
```

**Windows (CMD):**
```cmd
set GITHUB_TOKEN=your_token_here
```

**Windows (PowerShell):**
```powershell
$env:GITHUB_TOKEN="your_token_here"
```

## Usage

### Unfollow Non-Followers

```bash
# Preview who you will unfollow (without executing)
python github_unfollow_nonfollowers.py --dry-run

# Execute unfollow
python github_unfollow_nonfollowers.py

# Execute unfollow, excluding specific accounts
python github_unfollow_nonfollowers.py --exclude user1 user2 @user3

# Execute unfollow with custom delay (0.5 seconds)
python github_unfollow_nonfollowers.py --sleep 0.5
```

### Follow Back

```bash
# Preview who you will follow (without executing)
python github_follow_back.py --dry-run

# Execute follow back
python github_follow_back.py

# Execute follow back, excluding specific accounts
python github_follow_back.py --exclude user1 user2 @user3

# Execute follow back with custom delay (0.5 seconds)
python github_follow_back.py --sleep 0.5
```

## Command Line Options

### Common options for both scripts:

| Option | Type | Default Value | Description |
|--------|------|---------------|-------------|
| `--dry-run` | flag | false | Displays only the list of users without executing actions |
| `--exclude` | list | [] | List of usernames to skip (space-separated) |
| `--sleep` | float | 0.3 | Delay in seconds between requests to GitHub API |

## Usage Examples

### Scenario 1: Safe testing before execution
```bash
# First check what will happen
python github_unfollow_nonfollowers.py --dry-run

# If everything looks good, execute the action
python github_unfollow_nonfollowers.py
```

### Scenario 2: Excluding friends
```bash
# Unfollow everyone except selected friends
python github_unfollow_nonfollowers.py --exclude torvalds gvanrossum

# Follow back everyone except bots
python github_follow_back.py --exclude dependabot github-actions
```

### Scenario 3: Slower execution for safety
```bash
# Increase delay to avoid rate limiting
python github_unfollow_nonfollowers.py --sleep 1.0
```

## Security

- **NEVER** commit your token to the repository
- Token is read only from the `GITHUB_TOKEN` environment variable
- Scripts use the official GitHub API with appropriate headers
- Default delay (0.3s) helps avoid rate limiting
- `--dry-run` mode allows safe preview before executing actions

## Rate Limiting

GitHub API has request limits:
- 5000 requests/hour for authenticated users
- Scripts automatically handle pagination for large lists
- `--sleep` parameter helps control request rate

## Troubleshooting

### Error: "Missing GITHUB_TOKEN environment variable"
- Make sure the token was correctly set as an environment variable
- Check if the token is still valid in GitHub settings

### Error: "403 Forbidden"
- Token may not have the required permissions (`user:follow`)
- Token may have expired - generate a new one

### Error: "Rate limit exceeded"
- Increase the `--sleep` parameter value (e.g., `--sleep 1.0`)
- Wait an hour for the API limit to reset

## License

This project is available under an open source license. You are free to use, modify, and distribute it.

## Author

Project created for managing GitHub followers.

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss the proposed changes.

## Disclaimer

- Use the tool responsibly and in accordance with GitHub's policies
- Don't abuse the API - respect rate limiting
- The author is not responsible for improper use of the tool
