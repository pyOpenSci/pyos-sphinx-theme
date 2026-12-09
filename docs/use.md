# Use this theme

To use this theme in a repository, follow these steps:

To install the theme, run:

```bash
pip install pyos-sphinx-theme
```

Then, in your `conf.py`, add:

```python
html_theme = "pyos_sphinx_theme"
```

This will build the theme in directory `docs/_build/html`. You can then
open `docs/_build/html/index.html` to see the theme in action.

## Search

Your site gets the same search as the
[pyOpenSci website](https://www.pyopensci.org). One search covers the website
and all of our guides. Readers open it with the search button in the header, or
with {kbd}`Ctrl` + {kbd}`K` ({kbd}`Cmd` + {kbd}`K` on a Mac).

Search is powered by [Algolia](https://www.algolia.com/), a hosted search
service that reads our published pages. This means that new pages
show up in search after they are published, not in your local preview.

If you'd rather search only the pages in your own site, turn it off in
`conf.py`:

```python
html_theme_options = {
    "pyos_search": False,
}
```

## Add a language selector

If you publish your site in more than one language, the theme can show a
language selector that takes readers to the same page in another language.

The theme expects English at the root of your site and every other
language in a folder named after its language code:

```text
https://www.example.org/my-guide/index.html      <- English
https://www.example.org/my-guide/es/index.html   <- Spanish
```

Building and publishing each language is up to your project. The theme
only adds the selector. It assumes every language has the same pages at
the same paths. A page missing from a translation gives a 404.

In your `conf.py`, configure the build language using Sphinx's `language`
setting, then list the published languages in `html_context`:

```python
language = "en"  # Sphinx's language for this build

html_context = {
    # Every language you publish, in the order to list them
    "languages": ["en", "es", "ja"],
    # The path your site is served from. Defaults to "/".
    "baseurl": "/my-guide/",
    # Optional display-name overrides (keys are published language codes).
    "language_names": {"en": "English", "es": "Español", "ja": "日本語"},
}

html_theme_options = {
    "pyos_docs_bar_end": ["language-selector"],
}
```

This places the selector in the white documentation bar on desktop and
in the documentation section of the mobile drawer. If you customize
`navbar_center`, keep `pyos-docs-nav` in it for the drawer placement.

Alternatively, put the selector in the purple header next to search:

```python
html_theme_options = {
    "navbar_persistent": ["language-selector", "search-button-field"],
}
```

Choose one placement to avoid duplicate visible selectors. The selector
only appears when `languages` lists 2 or more languages. Common language
names are provided by default; unknown codes are displayed as written unless
an override is supplied. The published directory names remain unchanged.

The links match your builder: `page.html` (or the configured
`html_link_suffix`) with `html`, and `page/` with `dirhtml`. Switching languages
opens the translated page without preserving query strings or anchors.
