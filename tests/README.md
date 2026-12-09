# Testing the language selector

Run `uv run nox -s tests` to execute the template and Sphinx integration
checks independently of the normal documentation build (`uv run nox -s docs-test`).
The tests session installs the theme and its test dependencies. To run unittest
outside Nox, install the theme first (`pip install -e . --group test`, with
pip 25.1 or newer), then run `python -m unittest discover -s tests -v`.
The integration tests fail if the theme entry point is missing, including in CI.

## Browser preview

With the theme and its dependencies installed in your active Python environment,
run the following commands from the repository root. The fixture does not alter
published documentation or advertise nonexistent translations.

```bash
python -m sphinx -b html -W tests/fixtures/language_selector _build/language-preview
python -m sphinx -b html -W -D language=es tests/fixtures/language_selector _build/language-preview/es
PYOS_TEST_SELECTOR_PLACEMENT=header python -m sphinx -b html -W tests/fixtures/language_selector _build/header-preview
PYOS_TEST_SELECTOR_PLACEMENT=header python -m sphinx -b html -W -D language=es tests/fixtures/language_selector _build/header-preview/es
```

Serve either output directory with `python -m http.server 8000 --directory
_build/language-preview` (or `_build/header-preview`). Open
<http://localhost:8000/>. Both builds intentionally use the same fixture
content; they test language switching, not translation quality. For `dirhtml`,
replace `-b html` with `-b dirhtml` and use fresh output directories.

Check the following in a browser:

- At widths of 320, 360, 375, 768, 992, and 1440 CSS px, test both placements
  in both languages with the selector closed and open. Verify that there is
  no horizontal scrolling, clipping, or duplicate visible controls. The white
  bar selector moves into the mobile drawer; the purple header selector stays
  in the header and shows a compact code on small screens.
- Open the language disclosure and other header menus. Verify that the list
  is not obscured and does not obscure controls unexpectedly. In the mobile
  drawer, the list should expand in the normal flow.
- Using only the keyboard, verify visible focus, opening the summary with
  Enter or Space, Tab navigation through links, and navigation only on
  activating a link. Note whether the lack of Escape/outside-click closing
  is disruptive; file a follow-up issue if needed.
- In the accessibility tree, check that the compact header control retains
  its full language label and that each link's `lang` matches its `hreflang`
  so endonyms are pronounced correctly.
- Switch languages in both directions from the nested installation page and
  confirm the destination exists and marks the correct current language.

Repeat the responsive and language-switching checks with the Packaging Guide
on a temporary downstream branch before releasing the theme.
