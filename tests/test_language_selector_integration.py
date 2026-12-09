"""Build a multilingual site with the installed theme and its real parent layout."""

import os
import subprocess
import sys
import tempfile
import unittest
from importlib.metadata import entry_points
from pathlib import Path

from bs4 import BeautifulSoup

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "language_selector"
SELECTOR = "details.pyos-language-selector"
SPANISH_NAME = "Español <b>&</b>"


class TestLanguageSelectorIntegration(unittest.TestCase):
    """Check rendered navigation rather than mocked Jinja layout blocks."""

    @classmethod
    def setUpClass(cls):
        """Fail early with an actionable message if the theme is not installed."""
        if not any(
            ep.name == "pyos_sphinx_theme"
            for ep in entry_points(group="sphinx.html_themes")
        ):
            raise RuntimeError("Install the theme first: pip install -e . (or run nox -s tests)")

    def test_language_links_in_real_layout(self):
        """Check both placements, builders, and current languages."""
        pages = {
            "html": {
                "index.html": "index.html",
                "guide/index.html": "guide/index.html",
                "guide/install.html": "guide/install.html",
            },
            "dirhtml": {
                "index.html": "",
                "guide/index.html": "guide/",
                "guide/install/index.html": "guide/install/",
            },
        }
        with tempfile.TemporaryDirectory() as tmp:
            for placement in ("docs-bar", "header"):
                for builder, paths in pages.items():
                    for language in ("en", "es"):
                        with self.subTest(placement=placement, builder=builder, language=language):
                            output = Path(tmp) / placement / builder / language
                            result = subprocess.run(
                                [
                                    sys.executable, "-m", "sphinx", "-b", builder,
                                    "-W", "--keep-going", "-D", f"language={language}",
                                    str(FIXTURE), str(output),
                                ],
                                env={
                                    **os.environ,
                                    "PYOS_TEST_SELECTOR_PLACEMENT": placement,
                                    "PYOS_TEST_ESCAPE_NAMES": "1",
                                },
                                capture_output=True,
                                text=True,
                                check=False,
                            )
                            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                            for filename, url_path in paths.items():
                                with self.subTest(page=filename):
                                    soup = BeautifulSoup(
                                        (output / filename).read_text(encoding="utf-8"),
                                        "html.parser",
                                    )
                                    self.assert_language_selectors(
                                        soup, url_path, language, placement
                                    )

    def assert_language_selectors(self, soup, url_path, language, placement):
        """Verify exact placement, escaped labels, and language link attributes."""
        if placement == "docs-bar":
            # `pyos-docs-nav` is in `navbar_center`, so PyData renders it in the
            # purple header (hidden by CSS) and in the drawer. With the white
            # bar, that makes 3 copies; only one is visible at a time.
            locations = (
                f".pyos-docs-bar__end {SELECTOR}",
                f"#pst-primary-sidebar .sidebar-header-items .pyos-docs-nav {SELECTOR}",
                f".bd-header .navbar-header-items .pyos-docs-nav {SELECTOR}",
            )
        else:
            # PyData 0.24 renders persistent items twice in the header, not in
            # the drawer. CSS displays the appropriate copy at each breakpoint.
            locations = (
                f".bd-header .navbar-persistent--container {SELECTOR}",
                f".bd-header .navbar-persistent--mobile {SELECTOR}",
            )
            self.assertFalse(soup.select(f"#pst-primary-sidebar {SELECTOR}"))
        self.assertEqual(len(soup.select(SELECTOR)), len(locations))
        names = {"en": "English", "es": SPANISH_NAME}
        for location in locations:
            with self.subTest(location=location):
                selectors = soup.select(location)
                self.assertEqual(len(selectors), 1, location)
                selector = selectors[0]
                summary = selector.select_one("summary")
                self.assertIsNotNone(summary)
                full_label = summary.select_one(".pyos-language-selector__full-label")
                self.assertIsNotNone(full_label)
                current_name = full_label.select_one(f'span[lang="{language}"]')
                self.assertIsNotNone(current_name)
                self.assertEqual(current_name.get_text(strip=True), names[language])
                compact = summary.select_one(".pyos-language-selector__compact-label")
                self.assertIsNotNone(compact)
                self.assertEqual(compact.get("aria-hidden"), "true")
                self.assertEqual(compact.get_text(strip=True), language.upper())
                self.assertIsNone(summary.select_one("b"))
                links = selector.select("a[hreflang]")
                # The fixture intentionally sets baseurl="/".
                self.assertEqual(
                    [(link["hreflang"], link["href"]) for link in links],
                    [("en", "/" + url_path), ("es", "/es/" + url_path)],
                )
                for link in links:
                    self.assertEqual(link.get("lang"), link["hreflang"])
                    self.assertEqual(link.get_text(strip=True), names[link["hreflang"]])
                    self.assertIsNone(link.select_one("b"))
                self.assertEqual(
                    [link["hreflang"] for link in links if link.get("aria-current") == "page"],
                    [language],
                )
