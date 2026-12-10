"""Regression tests for language links and their navigation placement."""

import unittest
from html.parser import HTMLParser
from pathlib import Path

from jinja2 import ChoiceLoader, DictLoader, Environment, FileSystemLoader, StrictUndefined

THEME = (
    Path(__file__).resolve().parents[1]
    / "src/pyos_sphinx_theme/theme/pyos_sphinx_theme"
)


class LanguageLinks(HTMLParser):
    """Collect language links and disclosure controls from rendered HTML."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.summaries = 0
        self.details = 0
        self.ids = []
        self.scripts = 0
        self.active_link = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        """Record language controls and link attributes."""
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "details" and attrs.get("class") == "pyos-language-selector":
            self.details += 1
        if tag == "summary":
            self.summaries += 1
        if tag == "script":
            self.scripts += 1
        if tag == "a" and "hreflang" in attrs:
            self.active_link = {**attrs, "text": ""}
            self.links.append(self.active_link)

    def handle_data(self, data):
        """Record the visible language name."""
        if self.active_link is not None:
            self.active_link["text"] += data

    def handle_endtag(self, tag):
        """Stop collecting a completed link's text."""
        if tag == "a":
            self.active_link = None


class TestLanguageSelector(unittest.TestCase):
    """Exercise the real Jinja templates without building all the docs."""

    def setUp(self):
        """Load theme templates and stand in for PyData's parent layout."""
        self.env = Environment(
            loader=ChoiceLoader([
                FileSystemLoader([THEME, THEME / "templates"]),
                DictLoader({
                    "pydata_sphinx_theme/layout.html": (
                        "{% block css %}{% endblock %}"
                        "{% block docs_navbar %}"
                        '<div class="sidebar-header-items">'
                        '{% include "pyos-docs-nav.html" %}'
                        "</div>{% endblock %}"
                    )
                }),
            ]),
            # Sphinx renders templates with autoescape disabled.
            autoescape=False,
            undefined=StrictUndefined,
        )
        self.env.globals["_"] = lambda text: text
        self.context = {
            "languages": ["en", "es"],
            "language": "en",
            "builder": "html",
            "pagename": "guide/install",
            "file_suffix": ".html",
            "link_suffix": ".html",
            "theme_pyos_docs_bar_end": ["language-selector"],
            "theme_pyos_docs_label": "Guide",
            "project": "Guide",
            "root_doc": "index",
            "pathto": lambda name: name + ".html",
            "theme_pyos_docs_home_label": "Home",
            "generate_header_nav_html": lambda **kwargs: "",
            "theme_header_links_before_dropdown": 4,
            "theme_header_dropdown_text": "More",
        }

    def render(self, template="language-selector.html", **kwargs):
        """Return parsed controls for a template and configuration."""
        return LanguageLinks(self.env.get_template(template).render(self.context | kwargs))

    def test_opt_in(self):
        """Omitted, empty, single-language, string, and non-sequence configs render nothing."""
        template = self.env.get_template("language-selector.html")
        context = {k: v for k, v in self.context.items() if k != "languages"}
        self.assertFalse(template.render(context).strip())
        for languages in (None, [], ["en"], "en", "en,es", True, False, 0, 5):
            with self.subTest(languages=languages):
                result = self.render(languages=languages)
                self.assertEqual(result.details, 0)
                self.assertEqual(result.scripts, 0)

    def test_html_paths_and_current_language(self):
        """Both language directions keep the nested page and site prefix."""
        for language, selected in (("en", 0), ("es", 1)):
            for baseurl in ("/my-guide", "/my-guide/", "/my-guide///"):
                with self.subTest(language=language, baseurl=baseurl):
                    result = self.render(language=language, baseurl=baseurl)
                    self.assertEqual([link["href"] for link in result.links], [
                        "/my-guide/guide/install.html",
                        "/my-guide/es/guide/install.html",
                    ])
                    self.assertEqual([i for i, link in enumerate(result.links)
                                      if link.get("aria-current") == "page"], [selected])

    def test_root_and_absolute_base(self):
        """Root deployments and full site URLs preserve their prefixes."""
        self.assertEqual(self.render().links[1]["href"], "/es/guide/install.html")
        result = self.render(baseurl="https://example.org/docs/")
        self.assertEqual(result.links[1]["href"], "https://example.org/docs/es/guide/install.html")

    def test_link_suffix(self):
        """Use the link suffix even if the output file suffix differs."""
        for suffix in (".htm", ""):
            with self.subTest(suffix=suffix):
                result = self.render(link_suffix=suffix)
                self.assertEqual(result.links[1]["href"], "/es/guide/install" + suffix)

    def test_dirhtml(self):
        """Handle root, nested index, and ordinary pages with dirhtml."""
        for page, path in (("index", ""), ("guide/index", "guide/"),
                           ("guide/install", "guide/install/")):
            with self.subTest(page=page):
                result = self.render(builder="dirhtml", pagename=page, baseurl="/docs/")
                self.assertEqual([link["href"] for link in result.links], [
                    "/docs/" + path, "/docs/es/" + path,
                ])

    def test_locale_and_names(self):
        """Normalize tags for matching but preserve configured folder names."""
        result = self.render(languages=["en", "es", "ja", "pt_BR", "it", "xx"],
                             language="pt-BR", language_names={"xx": "Custom"})
        self.assertEqual([link["text"] for link in result.links], [
            "English", "Español", "日本語", "Português (Brasil)", "Italiano", "Custom",
        ])
        self.assertEqual(result.links[3]["hreflang"], "pt-br")
        self.assertEqual(result.links[3]["lang"], "pt-br")
        self.assertEqual(result.links[3]["aria-current"], "page")
        self.assertEqual(result.links[3]["href"], "/pt_BR/guide/install.html")
        self.assertEqual(self.render(languages=["en", "xx"]).links[1]["text"], "xx")
        result = self.render(languages=["en", "de", "el", "bg"])
        self.assertEqual([link["text"] for link in result.links], [
            "English", "Deutsch", "Ελληνικά", "Български",
        ])

    def test_names_are_escaped(self):
        """Custom display names remain text rather than markup."""
        result = self.render(language_names={"es": '<script>alert(1)</script>'})
        self.assertEqual(result.links[1]["text"], '<script>alert(1)</script>')
        self.assertEqual(result.scripts, 0)

    def test_native_disclosure_and_multiple_instances(self):
        """Independent instances use native links and no JavaScript or IDs."""
        template = self.env.from_string('{% include "language-selector.html" %}' * 2)
        result = LanguageLinks(template.render(self.context))
        self.assertEqual(result.details, 2)
        self.assertEqual(result.summaries, 2)
        self.assertEqual(result.ids, [])
        self.assertEqual(result.scripts, 0)
        self.assertEqual(len(result.links), 4)

    def test_mobile_and_desktop_placement(self):
        """The white bar and existing mobile docs navigation each get one copy."""
        for setting in (["language-selector"], "language-selector.html",
                        "  language-selector  "):
            with self.subTest(setting=setting):
                result = self.render("layout.html", theme_pyos_docs_bar_end=setting)
                self.assertEqual(result.details, 2)
                drawer = self.render("pyos-docs-nav.html", theme_pyos_docs_bar_end=setting)
                self.assertEqual(drawer.details, 1)
                desktop = self.render("pyos-docs-nav.html", theme_pyos_docs_bar_end=setting,
                                      pyos_docs_bar_desktop=True)
                self.assertEqual(desktop.details, 0)
        self.assertEqual(self.render("layout.html", theme_pyos_docs_bar_end=[]).details, 0)
        self.assertEqual(self.render("layout.html", languages=["en"]).details, 0)


if __name__ == "__main__":
    unittest.main()
