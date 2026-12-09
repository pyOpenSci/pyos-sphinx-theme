"""Minimal multilingual site for language selector integration tests and previews."""

import os

project = "Language selector test"
html_theme = "pyos_sphinx_theme"
language = "en"
html_context = {"languages": ["en", "es"], "baseurl": "/"}
html_theme_options = {"pyos_docs_label": "Test guide"}

placement = os.environ.get("PYOS_TEST_SELECTOR_PLACEMENT", "docs-bar")
if placement == "docs-bar":
    html_theme_options["pyos_docs_bar_end"] = ["language-selector"]
elif placement == "header":
    html_theme_options["navbar_persistent"] = ["language-selector", "search-button-field"]
else:
    raise ValueError(f"Unknown language selector placement: {placement}")

if os.environ.get("PYOS_TEST_ESCAPE_NAMES") == "1":
    html_context["language_names"] = {"es": "Español <b>&</b>"}
