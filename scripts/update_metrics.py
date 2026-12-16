"""Render the profile's public GitHub metrics as a standalone SVG."""

import argparse
import json
import re
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[1] / "assets" / "sections" / "system-metrics.svg"
)
LOGIN = re.compile(r"[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+)*")
NEXT_LINK = re.compile(r';\s*rel="next"(?:\s*,|\s*$)')


def fetch_metrics(user: str) -> tuple[int, int]:
    """Count owned, non-fork public repositories and sum their stars."""
    repositories: dict[int, int] = {}
    page = 1
    while True:
        query = urlencode(
            dict(type="owner", sort="full_name", direction="asc", per_page=100, page=page)
        )
        request = Request(
            f"https://api.github.com/users/{user}/repos?{query}",
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "shadow-monarch-profile-metrics",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        with urlopen(request, timeout=20) as response:
            entries = json.load(response)
            more_pages = NEXT_LINK.search(response.headers.get("Link", ""))
        if not isinstance(entries, list):
            raise ValueError("expected a list of repositories")
        for entry in entries:
            if entry["private"] is False and entry["fork"] is False:
                repository_id = entry["id"]
                stars = entry["stargazers_count"]
                if type(repository_id) is not int or type(stars) is not int or stars < 0:
                    raise ValueError("invalid repository ID or star count")
                repositories[repository_id] = stars
        if not more_pages:
            return len(repositories), sum(repositories.values())
        page += 1


def render_metrics(metrics: tuple[int, int] | None) -> str:
    if metrics is None:
        repo_count = star_count = "—"
        description = "Public repository metrics are pending the first successful refresh."
    else:
        repo_count, star_count = (f"{value:,}" for value in metrics)
        description = (
            f"{repo_count} owned public repositories and {star_count} stars received, "
            "excluding forks."
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="194" viewBox="0 0 880 194" role="img" aria-labelledby="title desc">
  <title id="title">System metrics</title>
  <desc id="desc">{description}</desc>
  <defs>
    <linearGradient id="edge" x2="1" y2="1" gradientUnits="objectBoundingBox">
      <stop stop-color="#38BDF8" stop-opacity=".75"/>
      <stop offset=".52" stop-color="#7C3AED" stop-opacity=".32"/>
      <stop offset="1" stop-color="#7C3AED" stop-opacity=".82"/>
    </linearGradient>
    <linearGradient id="surface" x2="1" y2="1" gradientUnits="objectBoundingBox">
      <stop stop-color="#08090D"/>
      <stop offset=".63" stop-color="#15121F"/>
      <stop offset="1" stop-color="#08090D"/>
    </linearGradient>
    <pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse">
      <path d="M18 0H0V18" fill="none" stroke="#BCA6FC" stroke-opacity=".12"/>
    </pattern>
  </defs>
  <path d="M18 1H862L879 18V176L862 193H18L1 176V18Z" fill="url(#surface)" stroke="url(#edge)" stroke-width="2"/>
  <path d="M24 24H856V170H24Z" fill="url(#grid)"/>
  <path d="M36 30H418V155l-9 9H36Zm426 0H844V155l-9 9H462Z" fill="#15121F" fill-opacity=".86" stroke="#A78BFA" stroke-opacity=".36"/>
  <path d="M36 54V30h24m402 24V30h24M394 164h15l9-9m402 9h15l9-9" fill="none" stroke="#38BDF8" stroke-opacity=".75"/>
  <path d="M62 77H392m96 0h330M440 43v108" stroke="#BCA6FC" stroke-opacity=".22"/>
  <path d="M435 97l5-5 5 5-5 5Z" fill="#38BDF8"/>
  <g font-family="ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace">
    <g fill="#BAE6FD" font-size="27" letter-spacing=".3">
      <text x="62" y="65">Public repositories</text>
      <text x="488" y="65">Stars received</text>
    </g>
    <g fill="#E2E8F0" font-size="58" font-weight="700" letter-spacing="1">
      <text x="60" y="138">{repo_count}</text>
      <text x="486" y="138">{star_count}</text>
    </g>
  </g>
</svg>
"""


def write_metrics(output: Path, svg: str) -> bool:
    if output.is_file() and output.read_text(encoding="utf-8") == svg:
        return False

    # Replace the previous snapshot only after the entire new SVG is written.
    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=output.parent, delete=False
        ) as temporary:
            temporary_path = Path(temporary.name)
            temporary.write(svg)
        temporary_path.replace(output)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--user", help="GitHub login to retrieve public metrics for")
    mode.add_argument("--pending", action="store_true", help="render the offline pending card")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="SVG output path")
    args = parser.parse_args()
    if args.user is not None and (len(args.user) > 39 or not LOGIN.fullmatch(args.user)):
        parser.error("--user must be a valid GitHub login")

    try:
        metrics = None if args.pending else fetch_metrics(args.user)
        changed = write_metrics(args.output, render_metrics(metrics))
    except HTTPError as error:
        print(f"GitHub metrics request failed (HTTP {error.code}).", file=sys.stderr)
        return 1
    except (URLError, TimeoutError):
        print("GitHub metrics request could not connect or timed out.", file=sys.stderr)
        return 1
    except (KeyError, TypeError, ValueError):
        print("GitHub returned unexpected repository data.", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"Could not save the metrics card: {error}", file=sys.stderr)
        return 1
    print("Metrics card updated." if changed else "Metrics card already current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
