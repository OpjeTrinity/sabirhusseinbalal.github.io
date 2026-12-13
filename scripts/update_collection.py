#!/usr/bin/env python3
"""Regenerate game and contributor data from game folders and merged PRs."""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://sabirhusseinbalal.github.io"
GAMES_DIR = ROOT / "games"
DATA_DIR = ROOT / "data"
GAMES_DATA_FILE = DATA_DIR / "games.json"
HISTORY_FILE = DATA_DIR / "contributor-history.json"
README_FILE = ROOT / "README.md"

GAMES_START = "<!-- GAMES:START -->"
GAMES_END = "<!-- GAMES:END -->"
REQUIRED_FILES = ("index.html", "style.css", "script.js")
GITHUB_API = "https://api.github.com"


class GamePageParser(HTMLParser):
    """Read a game's title and the metadata used by the collection page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title_parts: list[str] = []
        self.meta: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attributes = {key.lower(): (value or "") for key, value in attrs}

        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            name = attributes.get("name", "").strip().lower()
            if name:
                self.meta[name] = attributes.get("content", "").strip()

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)


def is_bot(username: str, account_type: str | None = None) -> bool:
    """Exclude GitHub bot accounts from the human contributor list."""
    return account_type == "Bot" or username.casefold().endswith("[bot]")


def split_values(value: str) -> list[str]:
    return list(dict.fromkeys(
        item.strip().lower()
        for item in value.split(",")
        if item.strip()
    ))


def markdown_cell(value: object) -> str:
    text = str(value).replace("\\", "\\\\").replace("|", "\\|")
    return " ".join(text.replace("\r", " ").replace("\n", " ").split())


def read_json(path: Path, *, default: object | None = None) -> object:
    if not path.is_file():
        if default is not None:
            return default
        raise SystemExit(f"Required file was not found: {path.relative_to(ROOT)}")

    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc
    except OSError as exc:
        raise SystemExit(f"Could not read {path.relative_to(ROOT)}: {exc}") from exc


def fetch_merged_pr_authors() -> dict[str, tuple[str, str]]:
    """Return login -> (display login, earliest merged_at) for merged PR authors."""
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repository = os.environ.get("GITHUB_REPOSITORY", "").strip()

    if not token or not repository:
        if os.environ.get("GITHUB_ACTIONS", "").lower() == "true":
            raise SystemExit(
                "GITHUB_TOKEN and GITHUB_REPOSITORY are required in GitHub Actions."
            )
        print("GitHub API credentials not set; using existing history and game folders.")
        return {}

    authors: dict[str, tuple[str, str]] = {}
    page = 1

    while True:
        query = urlencode({"state": "closed", "per_page": 100, "page": page})
        url = f"{GITHUB_API}/repos/{repository}/pulls?{query}"
        request = Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "small-browser-games-collection-updater",
            },
        )

        try:
            with urlopen(request, timeout=30) as response:
                pull_requests = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            details = exc.read().decode("utf-8", errors="replace")
            raise SystemExit(
                f"GitHub API request failed (HTTP {exc.code}): {details}"
            ) from exc
        except (URLError, TimeoutError) as exc:
            raise SystemExit(f"Could not reach the GitHub API: {exc}") from exc
        except json.JSONDecodeError as exc:
            raise SystemExit(f"GitHub returned invalid JSON: {exc}") from exc

        if not isinstance(pull_requests, list):
            raise SystemExit("GitHub returned an unexpected pull-request response.")

        for pull_request in pull_requests:
            if not isinstance(pull_request, dict) or not pull_request.get("merged_at"):
                continue

            user = pull_request.get("user")
            if not isinstance(user, dict):
                continue

            username = user.get("login")
            account_type = user.get("type")
            merged_at = pull_request.get("merged_at")

            if (
                not isinstance(username, str)
                or not username.strip()
                or not isinstance(merged_at, str)
                or is_bot(username, account_type)
            ):
                continue

            username = username.strip()
            key = username.casefold()
            previous = authors.get(key)
            if previous is None or merged_at < previous[1]:
                authors[key] = (username, merged_at)

        if len(pull_requests) < 100:
            break
        page += 1

    return authors


def load_history() -> tuple[list[dict], dict[str, dict], set[int]]:
    """Read old and new history formats while dropping the obsolete firstGame key."""
    raw = read_json(HISTORY_FILE)
    if not isinstance(raw, dict) or not isinstance(raw.get("contributors"), list):
        raise SystemExit("data/contributor-history.json must contain a contributors array.")

    history: list[dict] = []
    by_username: dict[str, dict] = {}
    used_numbers: set[int] = set()

    for record in raw["contributors"]:
        if not isinstance(record, dict):
            raise SystemExit("Every contributor-history record must be an object.")

        username = record.get("username")
        number = record.get("number")
        if not isinstance(username, str) or not username.strip():
            raise SystemExit("Invalid contributor username in contributor-history.json.")
        if type(number) is not int or number < 1:
            raise SystemExit(f"Invalid contributor number for {username}.")

        username = username.strip()
        if is_bot(username):
            continue

        key = username.casefold()
        if key in by_username:
            raise SystemExit(f"Duplicate contributor username: {username}")
        if number in used_numbers:
            raise SystemExit(f"Duplicate contributor number: {number}")

        # Only these fields are kept in the new clean history format.
        clean_record = {"username": username, "number": number, "games": 0}
        history.append(clean_record)
        by_username[key] = clean_record
        used_numbers.add(number)

    return history, by_username, used_numbers


def scan_games() -> tuple[list[dict], dict[str, str], dict[str, int]]:
    """Read valid game folders and count each author's currently listed games."""
    games: list[dict] = []
    folder_usernames: dict[str, str] = {}
    game_counts: dict[str, int] = defaultdict(int)

    if not GAMES_DIR.is_dir():
        raise SystemExit("The games/ directory was not found.")

    for user_folder in sorted(GAMES_DIR.iterdir(), key=lambda path: path.name.casefold()):
        if not user_folder.is_dir() or is_bot(user_folder.name):
            continue

        username = user_folder.name.strip()
        if not username:
            continue
        user_key = username.casefold()
        folder_usernames.setdefault(user_key, username)

        for game_folder in sorted(user_folder.iterdir(), key=lambda path: path.name.casefold()):
            if not game_folder.is_dir():
                continue

            if not all((game_folder / filename).is_file() for filename in REQUIRED_FILES):
                print(
                    f"Skipping incomplete game folder: "
                    f"{game_folder.relative_to(ROOT)}",
                    file=sys.stderr,
                )
                continue

            index_file = game_folder / "index.html"
            try:
                source = index_file.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                raise SystemExit(f"Could not read {index_file.relative_to(ROOT)}: {exc}") from exc

            parser = GamePageParser()
            parser.feed(source)
            parser.close()
            title = " ".join("".join(parser.title_parts).split())

            game_url = f"games/{username}/{game_folder.name}/"
            games.append({
                "name": title or game_folder.name.replace("-", " ").title(),
                "author": username,
                "url": game_url,
                "description": parser.meta.get("description", "").strip(),
                "platforms": split_values(parser.meta.get("game:platforms", "")),
                "controls": split_values(parser.meta.get("game:controls", "")),
                "tags": split_values(parser.meta.get("game:tags", "")),
                "firstContributor": False,
            })
            game_counts[user_key] += 1

    return games, folder_usernames, game_counts


def previous_first_contributor_url() -> str | None:
    """Keep the existing first-contributor badge on its original game when possible."""
    if not GAMES_DATA_FILE.is_file():
        return None
    previous = read_json(GAMES_DATA_FILE)
    if not isinstance(previous, dict) or not isinstance(previous.get("games"), list):
        raise SystemExit("data/games.json has an invalid structure.")

    for game in previous["games"]:
        if isinstance(game, dict) and game.get("firstContributor") is True:
            url = game.get("url")
            if isinstance(url, str):
                return url
    return None


def update_readme(games: list[dict]) -> str:
    """Return README text with only the generated Games table replaced."""
    try:
        # Preserve README line endings outside the managed Games table.
        with README_FILE.open("r", encoding="utf-8", newline="") as file:
            readme = file.read()
    except OSError as exc:
        raise SystemExit(f"Could not read README.md: {exc}") from exc

    if readme.count(GAMES_START) != 1 or readme.count(GAMES_END) != 1:
        raise SystemExit(
            "README.md must contain exactly one GAMES:START and one GAMES:END marker."
        )

    start = readme.index(GAMES_START) + len(GAMES_START)
    start_line_end = readme.find("\n", start)
    end = readme.index(GAMES_END)
    if start_line_end == -1 or end <= start_line_end:
        raise SystemExit("The README game markers are in the wrong order.")

    newline = "\r\n" if "\r\n" in readme else "\n"
    table_lines = ["| Game | Made by | Play |", "|:---|:---|:---:|"]
    for game in games:
        game_url = f"{SITE_URL}/{game['url']}"
        author = markdown_cell(game["author"])
        author_cell = f"[@{author}](https://github.com/{author})"
        if game.get("firstContributor") is True:
            author_cell += " <sup>1st contributor</sup>"
        table_lines.append(
            f"| {markdown_cell(game['name'])} | {author_cell} | [Play]({game_url}) |"
        )

    if not games:
        table_lines.append("| No games yet | — | — |")

    return (
        readme[:start_line_end + 1]
        + newline.join(table_lines)
        + newline
        + readme[end:]
    )


def write_json_atomic(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(data, indent=4, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def main() -> None:
    argument_parser = argparse.ArgumentParser(description=__doc__)
    argument_parser.add_argument(
        "--offline",
        action="store_true",
        help="Skip the GitHub API and use existing history plus game folders only.",
    )
    args = argument_parser.parse_args()

    history, history_by_username, used_numbers = load_history()
    games, folder_usernames, game_counts = scan_games()

    merged_pr_authors = {} if args.offline else fetch_merged_pr_authors()

    # New contributors with merged PRs are numbered by their first merge date.
    new_pr_authors = sorted(
        merged_pr_authors.values(),
        key=lambda item: (item[1], item[0].casefold()),
    )
    for username, _merged_at in new_pr_authors:
        key = username.casefold()
        if key in history_by_username:
            continue
        next_number = max(used_numbers, default=0) + 1
        record = {"username": username, "number": next_number, "games": 0}
        history.append(record)
        history_by_username[key] = record
        used_numbers.add(next_number)
        print(f"New contributor: {username} (#{next_number})")

    # Also retain game-folder owners who contributed directly without a PR.
    for key, username in sorted(folder_usernames.items(), key=lambda item: item[0]):
        if key in history_by_username:
            continue
        next_number = max(used_numbers, default=0) + 1
        record = {"username": username, "number": next_number, "games": 0}
        history.append(record)
        history_by_username[key] = record
        used_numbers.add(next_number)
        print(f"New game-folder contributor: {username} (#{next_number})")

    # Recalculate live game counts from games/<username>/<game>/ every run.
    for record in history:
        record["games"] = game_counts.get(record["username"].casefold(), 0)

    # Preserve the existing first-contributor badge without storing firstGame in history.
    badge_url = previous_first_contributor_url()
    game_urls = {game["url"] for game in games}
    if badge_url not in game_urls:
        badge_url = None
    if badge_url is None:
        first_contributor = next(
            (person for person in history if person["number"] == 1),
            None,
        )
        if first_contributor is not None:
            first_user_key = first_contributor["username"].casefold()
            badge_url = next(
                (
                    game["url"]
                    for game in games
                    if game["author"].casefold() == first_user_key
                ),
                None,
            )
    for game in games:
        game["firstContributor"] = game["url"] == badge_url

    history.sort(key=lambda person: person["number"])
    contributors = [
        {
            "username": person["username"],
            "profile": f"https://github.com/{person['username']}",
            "number": person["number"],
            "games": person["games"],
        }
        for person in history
    ]

    games_data = {
        "games": games,
        "contributors": contributors,
        "totalGames": len(games),
        "totalContributors": len(contributors),
    }
    history_data = {
        "contributors": [
            {
                "username": person["username"],
                "number": person["number"],
                "games": person["games"],
            }
            for person in history
        ]
    }

    # Validate README markers before changing any generated data files.
    updated_readme = update_readme(games)

    write_json_atomic(GAMES_DATA_FILE, games_data)
    write_json_atomic(HISTORY_FILE, history_data)
    with README_FILE.open("w", encoding="utf-8", newline="") as file:
        file.write(updated_readme)

    print(f"Games: {len(games)}")
    print(f"Contributors: {len(contributors)}")
    print("Updated data/games.json, data/contributor-history.json and the README Games table.")


if __name__ == "__main__":
    main()
