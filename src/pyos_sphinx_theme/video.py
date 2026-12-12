"""Allows to embed Google Drive and YouTube videos into our docs."""

import re
from urllib.parse import parse_qs, urlparse

from docutils import nodes
from docutils.parsers.rst import Directive
from docutils.parsers.rst.directives import positive_int

IFRAME_TEMPLATE = '<iframe width="{width}" height="{height}" src="{src}" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>'  # noqa: E501

# Drive and YouTube video IDs only contain these characters
_VIDEO_ID_RE = re.compile(r"[A-Za-z0-9_-]+")


def _is_host(host: str, domain: str) -> bool:
    """Return True if host is `domain` or a subdomain of it (e.g. www.youtube.com)."""
    return host == domain or host.endswith("." + domain)


class Video(Directive):
    """Embed a video into the documentation."""

    arguments = 1
    final_argument_whitespace = False
    has_content = True

    option_spec = {"width": positive_int, "height": positive_int}

    def run(self):
        """Embed the video into the documentation."""
        link = self.content[0].strip()
        # Video window defaults to a 16:9 ratio
        width = self.options.get("width", 533)
        height = self.options.get("height", 300)

        # Parse the URL and check its host instead of matching substrings,
        # so links like https://evil.net/youtube.com/... are rejected.
        parsed = urlparse(link)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in ("http", "https"):
            raise ValueError(f"Unidentified video link: {link}")

        # Google Drive: parse the "share" link and insert its UID into an iframe
        # Link ref: https://drive.google.com/file/d/1vtr54KvM7Vr01wZ1uz0bOrpDvnMGmKy8/view?usp=share_link
        if host == "drive.google.com" and parsed.path.startswith("/file/d/"):
            uid = parsed.path.split("/")[3]
            src = f"https://drive.google.com/file/d/{uid}/preview"
        # Youtube
        # Link ref: https://www.youtube.com/watch?v=dQw4w9WgXcQ
        elif _is_host(host, "youtube.com") and parsed.path == "/watch":
            uid = parse_qs(parsed.query).get("v", [""])[0]
            src = f"https://www.youtube.com/embed/{uid}"
        else:
            raise ValueError(f"Unidentified video link: {link}")

        # The UID is inserted into raw HTML, so only allow safe ID characters
        if not _VIDEO_ID_RE.fullmatch(uid):
            raise ValueError(f"Invalid video ID in link: {link}")

        iframe = IFRAME_TEMPLATE.format(width=width, height=height, src=src)

        # Use a raw pass-through node
        para = nodes.raw("", iframe, format="html")
        return [para]
