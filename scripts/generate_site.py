#!/usr/bin/env python3

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://sabirhusseinbalal.github.io"
DATA_FILE = ROOT / "data" / "games.json"
INDEX_FILE = ROOT / "index.html"
SITEMAP_FILE = ROOT / "sitemap.xml"


def read_text(path: Path) -> str:
    try:
        # Keep the file's original newline style so generated sections do not
        # cause unrelated line-ending changes across the whole homepage.
        with path.open("r", encoding="utf-8", newline="") as file:
            return file.read()
    except OSError as exc:
        raise SystemExit(f"Could not read {path.relative_to(ROOT)}: {exc}") from exc


def escape(value: object) -> str:
    return html.escape(str(value), quote=True)


def marker_block(source: str, start_marker: str, end_marker: str, content: str) -> str:
    """Replace only the content between one unique pair of HTML comments."""
    if source.count(start_marker) != 1 or source.count(end_marker) != 1:
        raise SystemExit(
            f"index.html must contain exactly one {start_marker} and one {end_marker}."
        )

    start = source.index(start_marker) + len(start_marker)
    end = source.index(end_marker)
    if end < start:
        raise SystemExit(f"Markers are in the wrong order: {start_marker} / {end_marker}")

    newline = "\r\n" if "\r\n" in source else "\n"
    rendered_content = content.replace("\r\n", "\n").replace("\n", newline)
    return source[:start] + newline + rendered_content + newline + source[end:]


def game_path(raw_path: object) -> str:
    """Return a safe, site-relative URL for a generated game directory."""
    if not isinstance(raw_path, str):
        raise SystemExit(f"Invalid game URL in {DATA_FILE.relative_to(ROOT)}: {raw_path!r}")

    parts = raw_path.strip("/").split("/")
    if (
        len(parts) != 3
        or parts[0] != "games"
        or any(part in {"", ".", ".."} for part in parts)
    ):
        raise SystemExit(f"Unsafe game URL in games.json: {raw_path!r}")

    encoded = "/".join(quote(part, safe="-._~") for part in parts)
    return encoded + "/"


def format_label(value: str) -> str:
    value = value.replace("-", " ").replace("_", " ")
    return re.sub(r"\b\w", lambda match: match.group(0).upper(), value)


def render_meta_group(label: str, values: object, css_type: str) -> str:
    if not isinstance(values, list):
        return ""

    safe_values = [
        value.strip()
        for value in values
        if isinstance(value, str) and value.strip()
    ]
    if not safe_values:
        return ""

    chips = "\n".join(
        f'<span class="game-chip {css_type}">{escape(format_label(value))}</span>'
        for value in safe_values
    )
    return (
        '<div class="game-meta-group">\n'
        f'  <span class="game-meta-label">{escape(label)}</span>\n'
        f'{chips}\n'
        '</div>'
    )


def render_game(game: dict) -> str:
    name = game.get("name") if isinstance(game.get("name"), str) else "Untitled Game"
    author = game.get("author") if isinstance(game.get("author"), str) else "Unknown"
    relative_url = game_path(game.get("url"))
    author_url = "https://github.com/" + quote(author, safe="-._~")

    # The badge is retained as a single game-level flag. Contributor history
    # no longer needs a firstGame field.
    is_first_contributor_game = game.get("firstContributor") is True
    classes = "game first-contributor-game" if is_first_contributor_game else "game"
    badge = '<span class="game-badge">1st contributor</span>\n' if is_first_contributor_game else ""

    description = game.get("description")
    description_html = ""
    if isinstance(description, str) and description.strip():
        description_html = f'<p class="game-description">{escape(description.strip())}</p>\n'

    meta_groups = "\n".join(
        part
        for part in (
            render_meta_group("Devices", game.get("platforms"), "platform"),
            render_meta_group("Controls", game.get("controls"), "control"),
            render_meta_group("Tags", game.get("tags"), "tag"),
        )
        if part
    )
    meta_html = f'<div class="game-meta">\n{meta_groups}\n</div>\n' if meta_groups else ""

    return (
        f'<div class="{classes}">\n'
        f'{badge}'
        '  <div class="game-info">\n'
        f'    <h3>{escape(name)}</h3>\n'
        '    <p class="game-author">by '
        f'<a href="{escape(author_url)}" target="_blank" rel="noopener noreferrer">{escape(author)}</a>'
        '</p>\n'
        f'    {description_html}'
        f'    {meta_html}'
        '  </div>\n'
        '  <div class="game-actions">\n'
        f'    <a class="play-link" href="{escape(relative_url)}" target="_blank" rel="noopener noreferrer">Play</a>\n'
        '  </div>\n'
        '</div>'
    )


def render_contributor(person: dict) -> str:
    username = person.get("username")
    number = person.get("number")
    game_count = person.get("games", 0)

    if not isinstance(username, str) or not username.strip():
        raise SystemExit("Invalid contributor username in data/games.json")
    if type(number) is not int or number < 1:
        raise SystemExit(f"Invalid contributor number for {username!r} in data/games.json")
    if type(game_count) is not int or game_count < 0:
        raise SystemExit(f"Invalid game count for {username!r} in data/games.json")

    username = username.strip()
    encoded_username = quote(username, safe="-._~")
    profile_url = f"https://github.com/{encoded_username}"
    avatar_url = f"https://github.com/{encoded_username}.png?size=112"
    game_label = "game" if game_count == 1 else "games"

    return (
        '<div class="contributor">\n'
        f'  <img src="{escape(avatar_url)}" alt="{escape(username)} profile picture" '
        'width="56" height="56" loading="lazy">\n'
        '  <div>\n'
        f'    <h3>#{number} {escape(username)}</h3>\n'
        f'    <p>{game_count} {game_label}</p>\n'
        f'    <a href="{escape(profile_url)}" target="_blank" rel="noopener noreferrer">View profile</a>\n'
        '  </div>\n'
        '</div>'
    )


def write_sitemap(games: list[dict]) -> None:
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", namespace)
    urlset = ET.Element(f"{{{namespace}}}urlset")

    locations = [SITE_URL + "/"]
    for game in games:
        locations.append(SITE_URL + "/" + game_path(game.get("url")))

    # Keep URLs unique while preserving their order.
    for location in dict.fromkeys(locations):
        url_element = ET.SubElement(urlset, f"{{{namespace}}}url")
        ET.SubElement(url_element, f"{{{namespace}}}loc").text = location

    tree = ET.ElementTree(urlset)
    ET.indent(tree, space="  ")
    tree.write(SITEMAP_FILE, encoding="utf-8", xml_declaration=True)


def main() -> None:
    if not DATA_FILE.is_file():
        raise SystemExit("data/games.json was not found. Run the game-collection workflow first.")

    try:
        data = json.loads(read_text(DATA_FILE))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"data/games.json contains invalid JSON: {exc}") from exc

    if not isinstance(data, dict):
        raise SystemExit("data/games.json must contain a JSON object.")

    games = data.get("games", [])
    contributors = data.get("contributors", [])
    if not isinstance(games, list) or not isinstance(contributors, list):
        raise SystemExit("The 'games' and 'contributors' values must both be JSON arrays.")
    if not all(isinstance(game, dict) for game in games):
        raise SystemExit("Every item in data/games.json 'games' must be an object.")
    if not all(isinstance(person, dict) for person in contributors):
        raise SystemExit("Every item in data/games.json 'contributors' must be an object.")

    # Always display contributors in their permanent contributor-number order.
    contributors = sorted(contributors, key=lambda person: person.get("number", 0))

    homepage = read_text(INDEX_FILE)
    games_html = "\n".join(render_game(game) for game in games)
    if not games_html:
        games_html = '<p class="empty-message">No games have been added yet. Be the first to contribute!</p>'

    contributors_html = "\n".join(render_contributor(person) for person in contributors)
    if not contributors_html:
        contributors_html = '<p class="empty-message">No contributors yet. Be the first to contribute!</p>'

    homepage = marker_block(
        homepage,
        "<!-- TOTAL_GAMES:START -->",
        "<!-- TOTAL_GAMES:END -->",
        str(len(games)),
    )
    homepage = marker_block(
        homepage,
        "<!-- TOTAL_CONTRIBUTORS:START -->",
        "<!-- TOTAL_CONTRIBUTORS:END -->",
        str(len(contributors)),
    )
    homepage = marker_block(
        homepage,
        "<!-- GAMES:START -->",
        "<!-- GAMES:END -->",
        games_html,
    )
    homepage = marker_block(
        homepage,
        "<!-- CONTRIBUTORS:START -->",
        "<!-- CONTRIBUTORS:END -->",
        contributors_html,
    )

    # Do not let the host OS rewrite the original line endings in index.html.
    with INDEX_FILE.open("w", encoding="utf-8", newline="") as file:
        file.write(homepage)
    write_sitemap(games)

    print(f"Generated homepage with {len(games)} games and {len(contributors)} contributors.")
    print(f"Generated {SITEMAP_FILE.relative_to(ROOT)} with {len(games) + 1} URLs.")


if __name__ == "__main__":
    main()
