import json
import logging
import re
from datetime import datetime
from urllib import request, error

GITHUB_RELEASES_URL = "https://api.github.com/repos/armada-os/armada/releases"
DOWNLOAD_RE = re.compile(
    r"\[[^\]]*?(armada-\d{8}\.img(?:\.gz)?)[^\]]*\]\((https?://[^\s)]+)\)",
    re.IGNORECASE,
)
RAW_URL_RE = re.compile(
    r"https?://[^\s)]+/(?:release/)?(armada-\d{8}\.img(?:\.gz)?)(?:[?&#][^\s)]*)?",
    re.IGNORECASE,
)
RELEASES_MARKER = "<!-- latest-release -->"

log = logging.getLogger("mkdocs.hooks.generate_downloads")


def _fetch_json(url):
    req = request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "armada-docs-build",
        },
    )
    with request.urlopen(req, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def _extract_download(release):
    body = release.get("body") or ""
    match = DOWNLOAD_RE.search(body)
    if match:
        return {"name": match.group(1), "url": match.group(2)}

    match = RAW_URL_RE.search(body)
    if match:
        return {"name": match.group(1), "url": match.group(0)}

    return None


def _normalize_release_body(body):
    if not body:
        return body

    body = re.sub(r"\]\((?!https?://|mailto:|#)([^)]+)\)", lambda match: _normalize_link(match), body)

    lines = body.splitlines()
    normalized = []
    in_warning = False
    warning_lines = []

    for line in lines:
        stripped = line.strip()

        if stripped.startswith("> [!WARNING]"):
            in_warning = True
            warning_lines = ["!!! warning"]
            normalized.append("")
            continue

        if in_warning:
            if stripped.startswith(">"):
                text = stripped[1:].strip()
                if text:
                    warning_lines.append(f"    {text}")
                continue
            if not stripped:
                continue
            in_warning = False
            normalized.extend(warning_lines)
            normalized.append("")

        normalized.append(line)

    if in_warning:
        normalized.extend(warning_lines)

    return "\n".join(normalized).strip()


def _normalize_link(match):
    target = match.group(1)
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return match.group(0)
    normalized = target.strip()
    if normalized.startswith("/"):
        return match.group(0)
    return match.group(0).replace(f"({target})", f"(https://github.com/armada-os/armada/blob/main/{normalized})")


def _release_title(release):
    return release.get("name") or release.get("tag_name") or "Release"


def _release_date(release):
    published = release.get("published_at")
    if not published:
        return ""
    date = datetime.strptime(published[:10], "%Y-%m-%d")
    return f"{date:%B} {date.day}, {date.year}"


def _latest_release_to_markdown(release):
    """Render the latest release under its own version heading.

    The release body's "## Download" heading is dropped, since the page is
    already titled Downloads, and its other headings move down one level.
    """
    lines = [f"## Armada {_release_title(release)}", ""]
    date = _release_date(release)
    if date:
        lines += [f"Released {date}", ""]
    body = _normalize_release_body((release.get("body") or "").strip())
    body = re.sub(r"^##[ \t]+Download[ \t]*\n+", "", body, flags=re.MULTILINE | re.IGNORECASE)
    body = re.sub(r"^(#{2,5})(?=[ \t])", r"#\1", body, flags=re.MULTILINE)
    lines.append(body)
    return "\n".join(lines).rstrip() + "\n"


def _release_to_markdown(release):
    body = _normalize_release_body((release.get("body") or "").strip())
    if body:
        return body.rstrip() + "\n"
    return f"## {_release_title(release)}\n"


def on_page_markdown(markdown, page, config, files):
    """Fill the Downloads page with release data.

    The latest release replaces RELEASES_MARKER in downloads/index.md, so any
    hand-written content around the marker is kept. Older releases are
    appended at the end as a collapsed archive.
    """
    if page.file.src_uri != "downloads/index.md":
        return markdown
    if RELEASES_MARKER not in markdown:
        log.warning("downloads/index.md is missing %s; release notes were not added", RELEASES_MARKER)
        return markdown

    try:
        releases = _fetch_json(GITHUB_RELEASES_URL)
    except (error.URLError, error.HTTPError, ValueError):
        return markdown.replace(
            RELEASES_MARKER,
            "!!! warning\n\n"
            "    Unable to load release data from GitHub right now. Please check the GitHub releases page directly.",
        )

    visible = [
        release
        for release in releases
        if not release.get("draft") and (release.get("body") or _extract_download(release))
    ]

    if not visible:
        return markdown.replace(RELEASES_MARKER, "No published releases were found.")

    latest, *archive = visible
    markdown = markdown.replace(RELEASES_MARKER, _latest_release_to_markdown(latest))
    sections = [markdown.rstrip(), ""]

    if archive:
        sections.extend([
            "",
            "## Archive",
            "",
        ])
        for release in archive:
            sections.extend([
                '<details markdown="1">',
                f"<summary>{_release_title(release)}</summary>",
                "",
            ])
            sections.append(_release_to_markdown(release))
            sections.extend([
                "",
                "</details>",
                "",
            ])

    return "\n".join(sections)
