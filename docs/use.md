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
