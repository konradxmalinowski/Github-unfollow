#!/usr/bin/env python3
import os
import sys
import time
import argparse
import requests
from typing import Set, Tuple, Optional

API = "https://api.github.com"

def die(msg: str, code: int = 1):
    print(f"[ERROR] {msg}", file=sys.stderr)
    sys.exit(code)

def get_token() -> str:
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        die("Missing GITHUB_TOKEN environment variable (set PAT token with user:follow permission).")
    return token

def gh_session(token: str) -> requests.Session:
    s = requests.Session()
    s.headers.update({
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "follow-back-script"
    })
    return s

def get_authenticated_user(s: requests.Session) -> str:
    r = s.get(f"{API}/user")
    if r.status_code != 200:
        die(f"Failed to fetch user: {r.status_code} {r.text}")
    return r.json()["login"]

def paged_get(s: requests.Session, url: str) -> list:
    out = []
    params = {"per_page": 100}
    while url:
        r = s.get(url, params=params)
        if r.status_code != 200:
            die(f"Request failed {r.status_code}: {r.text}")
        out.extend(r.json())
        # parse Link header
        next_url = None
        link = r.headers.get("Link", "")
        if link:
            parts = [p.strip() for p in link.split(",")]
            for p in parts:
                if 'rel="next"' in p:
                    next_url = p[p.find("<")+1:p.find(">")]
                    break
        url = next_url
        params = {}
    return out

def get_following_and_followers(s: requests.Session, username: str) -> Tuple[Set[str], Set[str]]:
    following = {u["login"] for u in paged_get(s, f"{API}/users/{username}/following")}
    followers = {u["login"] for u in paged_get(s, f"{API}/users/{username}/followers")}
    return following, followers

def follow_user(s: requests.Session, username: str) -> Tuple[bool, Optional[str]]:
    r = s.put(f"{API}/user/following/{username}")
    if r.status_code in (204, 304):
        return True, None
    return False, f"{r.status_code} {r.text}"

def main():
    parser = argparse.ArgumentParser(description="Follow back on GitHub (follow those who follow you).")
    parser.add_argument("--dry-run", action="store_true", help="Show only who would be followed, without action.")
    parser.add_argument("--exclude", nargs="*", default=[],
                        help="List of usernames to skip (space-separated).")
    parser.add_argument("--sleep", type=float, default=0.3,
                        help="Delay between requests (s). Default 0.3.")
    args = parser.parse_args()

    token = get_token()
    s = gh_session(token)
    me = get_authenticated_user(s)
    print(f"[i] Logged in as: {me}")

    following, followers = get_following_and_followers(s, me)
    print(f"[i] You follow: {len(following)} | Follow you: {len(followers)}")

    to_follow = sorted(followers - following)
    if args.exclude:
        excl = {e.lstrip("@") for e in args.exclude}
        before = len(to_follow)
        to_follow = sorted({u for u in to_follow if u not in excl})
        print(f"[i] Excluded {before - len(to_follow)} account(s) (exclude).")

    if not to_follow:
        print("[i] No one new to follow.")
        return

    print(f"[i] Candidates to follow: {len(to_follow)}")
    for u in to_follow:
        print(f" - {u}")

    if args.dry_run:
        print("\n[dry-run] No changes made.")
        return

    print("\n[!] Starting follow...")
    ok = 0
    fail = 0
    for u in to_follow:
        success, err = follow_user(s, u)
        if success:
            ok += 1
            print(f"[ok] Follow: {u}")
        else:
            fail += 1
            print(f"[fail] {u}: {err}")
        time.sleep(args.sleep)

    print(f"\n[sum] Successful: {ok} | Errors: {fail}")

if __name__ == "__main__":
    main()
