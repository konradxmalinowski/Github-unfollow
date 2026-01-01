#!/usr/bin/env python3
import os
import sys
import time
import argparse
from typing import Set, Tuple, Optional
import requests

API = "https://api.github.com"

def die(msg: str, code: int = 1):
    print(f"[ERROR] {msg}", file=sys.stderr)
    sys.exit(code)

def get_token() -> str:
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        die("Brak zmiennej środowiskowej GITHUB_TOKEN z tokenem PAT (wymagane scope: user:follow).")
    return token

def gh_session(token: str) -> requests.Session:
    s = requests.Session()
    s.headers.update({
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "unfollow-nonfollowers-script"
    })
    return s

def get_authenticated_user(s: requests.Session) -> str:
    r = s.get(f"{API}/user")
    if r.status_code != 200:
        die(f"Nie udało się pobrać informacji o zalogowanym użytkowniku: {r.status_code} {r.text}")
    return r.json()["login"]

def paged_get(s: requests.Session, url: str) -> list:
    out = []
    params = {"per_page": 100}
    while url:
        r = s.get(url, params=params)
        if r.status_code != 200:
            die(f"Request failed {r.status_code}: {r.text}")
        out.extend(r.json())
        # parsowanie Link header
        next_url = None
        link = r.headers.get("Link", "")
        if link:
            parts = [p.strip() for p in link.split(",")]
            for p in parts:
                if 'rel="next"' in p:
                    next_url = p[p.find("<")+1:p.find(">")]
                    break
        url = next_url
        params = {}  # kolejne strony mają już parametry w URL
    return out

def get_following_and_followers(s: requests.Session, username: str) -> Tuple[Set[str], Set[str]]:
    following = {u["login"] for u in paged_get(s, f"{API}/users/{username}/following")}
    followers = {u["login"] for u in paged_get(s, f"{API}/users/{username}/followers")}
    return following, followers

def unfollow_user(s: requests.Session, username: str) -> Tuple[bool, Optional[str]]:
    r = s.delete(f"{API}/user/following/{username}")
    if r.status_code in (204, 304):
        return True, None
    return False, f"{r.status_code} {r.text}"

def main():
    parser = argparse.ArgumentParser(
        description="Unfollow na GitHubie tych, którzy Ciebie nie obserwują."
    )
    parser.add_argument("--dry-run", action="store_true", help="Tylko pokaż kogo bym odfollowował.")
    parser.add_argument("--exclude", nargs="*", default=[],
                        help="Lista loginów do pominięcia (spacja rozdzielana).")
    parser.add_argument("--sleep", type=float, default=0.3,
                        help="Opóźnienie (sekundy) między requestami DELETE (domyślnie 0.3).")
    args = parser.parse_args()

    token = get_token()
    s = gh_session(token)
    me = get_authenticated_user(s)
    print(f"[i] Zalogowano jako: {me}")

    following, followers = get_following_and_followers(s, me)
    print(f"[i] Obserwujesz: {len(following)} | Obserwują Cię: {len(followers)}")

    nonfollowers = sorted(following - followers)
    if args.exclude:
        excl = {e.lstrip("@") for e in args.exclude}
        before = len(nonfollowers)
        nonfollowers = sorted({u for u in nonfollowers if u not in excl})
        print(f"[i] Pominąłem {before - len(nonfollowers)} kont(a) (exclude).")

    if not nonfollowers:
        print("[i] Wszyscy, których obserwujesz, obserwują Cię z powrotem. Nic do zrobienia.")
        return

    print(f"[i] Kandydaci do unfollow: {len(nonfollowers)}")
    for u in nonfollowers:
        print(f" - {u}")

    if args.dry_run:
        print("\n[dry-run] Nie wykonano żadnych zmian.")
        return

    print("\n[!] Rozpoczynam unfollow…")
    ok = 0
    fail = 0
    for u in nonfollowers:
        success, err = unfollow_user(s, u)
        if success:
            ok += 1
            print(f"[ok] Unfollow: {u}")
        else:
            fail += 1
            print(f"[fail] {u}: {err}")
        time.sleep(args.sleep)

    print(f"\n[sum] Udało się: {ok} | Błędy: {fail}")

if __name__ == "__main__":
    main()
