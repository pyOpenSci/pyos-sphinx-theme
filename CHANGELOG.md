# Changelog

## v0.4

Changes since v0.3.

### Branding and layout

* Brand color tokens and self-hosted Nunito Sans; fonts no longer load from Google Fonts ([#75](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/75) by @lwasser)
* Purple header and footer with a white logo ([#81](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/81) by @lwasser)
* Table styling with better contrast ([#82](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/82) by @lwasser, closes [#39](https://github.com/pyOpenSci/pyos-sphinx-theme/issues/39))
* pyOpenSci website menu in the header, with a second bar below it for each guide's own sections ([#84](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/84) by @lwasser)
* Site search is now the pyOpenSci Algolia search, so one search covers the website and every guide ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser)
* Social links and updated footer text in the footer ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser)
* Opt-in language selector for sites published in more than one language ([#85](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/85) by @InessaPawson)

### Configuration

* `ogp_site_name` and `copyright` can be set per book in `conf.py`. `ogp_site_name` now defaults to the Sphinx `project` name ([#65](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/65) by @InessaPawson, closes [#41](https://github.com/pyOpenSci/pyos-sphinx-theme/issues/41))
* New theme options for the header: `pyos_site_nav`, `pyos_site_nav_active`, `pyos_docs_label`, `pyos_docs_home_label`, and `pyos_docs_bar_end` ([#84](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/84) by @lwasser)
* New theme options for search and the footer: `pyos_search`, `pyos_search_app_id`, `pyos_search_api_key`, `pyos_search_index_name`, and `pyos_footer_links` ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser)
* To turn on the language selector, add `"language-selector"` to `pyos_docs_bar_end` and list your languages in `html_context` ([#85](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/85) by @InessaPawson)

### Breaking or noticeable changes

* Python 3.12 or later is required (was 3.9) ([#74](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/74) by @lwasser)
* `pydata-sphinx-theme` goes from 0.16.0 to 0.25.0, which requires Sphinx 8.2 or later
* Dark mode is turned off, so sites are light only ([#81](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/81) by @lwasser)
* The default `external_links` are replaced by the pyOpenSci site menu. If your `conf.py` sets `external_links`, they now appear in the second bar, so drop any that repeat the site menu ([#84](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/84) by @lwasser)
* Search covers the whole pyOpenSci site instead of only your docs. Set `pyos_search` to `False` to go back to PyData's search ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser)
* Icon links are no longer in the header. `icon_links` and `github_url` only show if you set `navbar_end` to `["navbar-icon-links"]`. The default Mastodon link is now in the footer ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser)
* The header logo links to pyopensci.org instead of the docs home page ([#84](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/84) by @lwasser)
* If your `conf.py` sets its own `logo` images, remove them or use a white logo, because the header is now purple ([#81](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/81) by @lwasser)

### Fixes and security

* Fix a crash when `ogp_social_cards` is `None` ([#65](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/65) by @InessaPawson)
* Stricter URL parsing in the video directive ([#89](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/89) by @InessaPawson)
* Added a security policy ([#56](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/56) by @willingc)

### Infrastructure

* Hardened PyPI publishing workflow ([#88](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/88) by @InessaPawson)
* Restricted workflow token permissions ([#90](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/90) by @InessaPawson)
* Pinned GitHub Actions with a lock file ([#70](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/70) by @lwasser)
* Added a zizmor pre-commit hook ([#67](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/67) by @willingc)
* nox now uses uv, with a `uv.lock` file ([#74](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/74) by @lwasser)
* Netlify previews for pull requests ([#73](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/73) by @lwasser)
* Updated Sass and npm dependencies, with Dependabot turned on for them ([#80](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/80) by @lwasser)
* Tests for the language selector run with `nox -s tests` ([#85](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/85) by @InessaPawson)

### Docs

* Refined theme description ([#64](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/64) by @InessaPawson)
* Made the copyright year automatic ([#72](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/72) by @lwasser)
* Search and language selector setup in `docs/use.md` ([#92](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/92) by @lwasser, [#85](https://github.com/pyOpenSci/pyos-sphinx-theme/pull/85) by @InessaPawson)

## New Contributors

* @InessaPawson
* @willingc

**Full Changelog**: https://github.com/pyOpenSci/pyos-sphinx-theme/compare/v0.3...v0.4
