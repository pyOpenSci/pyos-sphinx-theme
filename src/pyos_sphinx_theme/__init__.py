"""A lightweight theme for pyOpenSci."""

import copy
from datetime import datetime
from pathlib import Path

from pydata_sphinx_theme.utils import (
    config_provided_by_user,
    get_theme_options_dict,
)

# from sphinx_book_theme import hash_assets_for_files
from sphinx.util import logging

__version__ = "0.3"
current_year = datetime.now().year
organization_name = "pyOpenSci"

LOGGER = logging.getLogger(__name__)

THIS_PATH = Path(__file__).parent.resolve()
THEME_PATH = THIS_PATH / "theme" / "pyos_sphinx_theme"
TEMPLATE_PATH = THEME_PATH / "templates"
# White logo for the brand-purple header (matches the Hugo site).
LOGO_WHITE = str(
    (THEME_PATH / "static" / "images" / "logo-white.png").absolute()
).replace("\\", "/")
# Keep the older light/dark assets available for social cards etc.
LOGO_LIGHT = str(
    (THEME_PATH / "static" / "images" / "logo-light-mode.png").absolute()
).replace("\\", "/")
LOGO_DARK = str(
    (THEME_PATH / "static" / "images" / "logo-dark-mode.png").absolute()
).replace("\\", "/")

PYOPENSCI_LOGO_PACKAGE_GUIDE = str(
    (
        THEME_PATH / "static" / "images" / "pyopensci-logo-package-guide.png"
    ).absolute()
).replace("\\", "/")
PYOPENSCI_PYTHON_PACKAGE_GUIDE = str(
    (
        THEME_PATH / "static" / "images" / "pyopensci-python-package-guide.png"
    ).absolute()
).replace("\\", "/")

PYOS_SITE_URL = "https://www.pyopensci.org"

# Mirrored from pyopensci.github.io hugo.toml [[menu.main]]; keep in sync.
# Same order, labels and children; relative Hugo URLs made absolute.
# `external: true` matches `[menu.main.params] external = true` in Hugo.
PYOS_SITE_NAV = [
    {
        "name": "Peer Review",
        "children": [
            {
                "name": "About peer review",
                "url": f"{PYOS_SITE_URL}/about-peer-review/",
            },
            {
                "name": "How to submit a package",
                "url": f"{PYOS_SITE_URL}/how-to-submit-a-package-to-pyopensci/",
            },
            {
                "name": "Community partners",
                "url": f"{PYOS_SITE_URL}/partners/",
            },
            {
                "name": "Accepted packages",
                "url": f"{PYOS_SITE_URL}/python-packages/",
            },
            {
                "name": "Peer review guide",
                "url": f"{PYOS_SITE_URL}/software-peer-review/",
                "external": True,
            },
        ],
    },
    {
        "name": "Packaging",
        "children": [
            {
                "name": "Packaging resources",
                "url": f"{PYOS_SITE_URL}/python-packaging-science/",
            },
            {
                "name": "Our packages",
                "url": f"{PYOS_SITE_URL}/python-packages/",
            },
            {
                "name": "Package Guidebook",
                "url": f"{PYOS_SITE_URL}/python-package-guide/",
                "external": True,
            },
        ],
    },
    {
        "name": "Learn",
        "children": [
            {"name": "For Learners", "url": f"{PYOS_SITE_URL}/learn/"},
            {
                "name": "For Universities & Labs",
                "url": f"{PYOS_SITE_URL}/learn-universities-labs/",
            },
            {"name": "Blog", "url": f"{PYOS_SITE_URL}/blog/"},
            {"name": "Events", "url": f"{PYOS_SITE_URL}/events/"},
        ],
    },
    {
        "name": "Community",
        "children": [
            {
                "name": "Our Community",
                "url": f"{PYOS_SITE_URL}/our-community/",
            },
            {
                "name": "Handbook",
                "url": f"{PYOS_SITE_URL}/handbook/",
                "external": True,
            },
        ],
    },
    {
        "name": "Support Us",
        "children": [
            {
                "name": "Ways to Give",
                "url": f"{PYOS_SITE_URL}/ways-to-give/",
            },
            {"name": "Volunteer", "url": f"{PYOS_SITE_URL}/volunteer/"},
        ],
    },
]

# Mirrored from pyopensci.github.io hugo.toml [[params.footer.links]]; keep
# in sync. Same order, labels, icons and URLs.
PYOS_FOOTER_LINKS = [
    {
        "name": "Mastodon",
        "url": "https://fosstodon.org/@pyOpenSci",
        "icon": "fa-brands fa-mastodon",
        "rel_me": True,
    },
    {
        "name": "Bluesky",
        "url": "https://bsky.app/profile/pyopensci.org",
        "icon": "fa-solid fa-cloud",
    },
    {
        "name": "LinkedIn",
        "url": "https://www.linkedin.com/company/pyopensci",
        "icon": "fa-brands fa-linkedin",
    },
    {
        "name": "GitHub",
        "url": "https://github.com/pyOpenSci",
        "icon": "fa-brands fa-github",
    },
    {
        "name": "YouTube",
        "url": "https://www.youtube.com/@pyopensci",
        "icon": "fa-brands fa-youtube",
    },
]


def update_config(app):
    """Update the Sphinx config with theme-specific options."""
    # These are the theme options that will be used in the build.
    # Use PyData's helper so changes reach the page context
    # (`app.builder.theme_options`, falling back to the config).
    theme_options = get_theme_options_dict(app)

    # Social links in the footer, like the Hugo site.
    # Set `pyos_footer_links: []` to hide them.
    if "pyos_footer_links" not in theme_options:
        theme_options["pyos_footer_links"] = copy.deepcopy(PYOS_FOOTER_LINKS)

    # The pyOpenSci site nav replaces the old `external_links` default.
    # Set `pyos_site_nav: []` to hide it.
    if "pyos_site_nav" not in theme_options:
        theme_options["pyos_site_nav"] = copy.deepcopy(PYOS_SITE_NAV)

    if "logo" not in theme_options:
        # Header is brand purple, so always use the white logo.
        theme_options["logo"] = {
            "image_dark": LOGO_WHITE,
            "image_light": LOGO_WHITE,
        }

    # Logo links to the main pyOpenSci site, like the Hugo header.
    # Only set it if the user hasn't given a logo link of their own.
    if not theme_options.get("logo_link") and not (
        theme_options.get("logo") or {}
    ).get("link"):
        theme_options["logo_link"] = PYOS_SITE_URL

    if "header_links_before_dropdown" not in theme_options:
        theme_options["header_links_before_dropdown"] = 4

    # Dark mode is disabled for phase 1 of branding. Force light mode as
    # the default and hide the light/dark/auto theme switcher so
    # consuming sites get a light-only experience that matches the
    # Hugo site. Revisit when dark mode branding is scoped.
    if "default_mode" not in app.config.html_context:
        app.config.html_context["default_mode"] = "light"

    # Header slots: logo | pyOpenSci site nav | search.
    # `pyos-docs-nav` (this site's sections) is hidden in the purple bar
    # and shown in the white bar below it (layout.html); listing it here
    # puts it in PyData's mobile drawer, below the site nav.
    # `navbar_persistent` keeps PyData's default (`search-button-field`),
    # which PyData already drops when `disable_search` is set.
    if "navbar_start" not in theme_options:
        theme_options["navbar_start"] = ["navbar-logo"]

    if "navbar_center" not in theme_options:
        theme_options["navbar_center"] = ["pyos-site-nav", "pyos-docs-nav"]

    # Social links are in the footer, so the header has no icon links. A site
    # can add them back with `navbar_end: ["navbar-icon-links"]`.
    if "navbar_end" not in theme_options:
        theme_options["navbar_end"] = []

    # PyData's search-as-you-type looks for PyData's own search dialog,
    # which our Algolia search replaces (templates/pyos-search.html).
    if str(theme_options.get("pyos_search", True)).lower() == "true":
        theme_options["search_as_you_type"] = False

    # Social previews config
    social_cards = getattr(app.config, "ogp_social_cards", None) or {}

    if not config_provided_by_user(app, "ogp_site_name"):
        app.config.ogp_site_name = app.config.project or organization_name

    if not config_provided_by_user(app, "copyright"):
        app.config.copyright = f"{current_year}, {organization_name}"

    # If no html_logo is set then use a stock pyOpenSci logo
    if not config_provided_by_user(app, "html_logo") and not social_cards.get(
        "image"
    ):
        line_color = "#6D597A"
        social_cards["image"] = str(LOGO_LIGHT)
        social_cards["line_color"] = line_color

    app.config.ogp_social_cards = social_cards


def activate_extensions(app, extensions):
    """Activate extensions bundled with this theme.

    This also manually triggers the `config-inited` build step to account for
    added extensions that hook into this event.
    """
    # Remove all of the `config-inited` event listeners because they've
    # already triggered
    old_listeners = app.events.listeners["config-inited"]
    app.events.listeners["config-inited"] = []

    # Activate a few extensions by default
    for extension in extensions:
        # If it's already been activated just skip it
        if extension in app.config.extensions:
            continue
        app.setup_extension(extension)

    # Emit the config-inited event so that the new extensions run their hooks
    app.emit("config-inited", app.config)

    # Finally join back the lists
    app.events.listeners["config-inited"][:0] = old_listeners


def setup(app):
    """Initialize Sphinx extension."""
    app.add_html_theme("pyos_sphinx_theme", THEME_PATH)
    app.config.html_favicon = "https://www.pyopensci.org/images/favicon.ico"
    app.connect("builder-inited", update_config)
    app.config.templates_path.append(str(TEMPLATE_PATH))
    # app.connect("html-page-context", redirect_from_html_to_dirhtml)
    # app.add_css_file("static/styles/pyos-sphinx-theme.css")
    # app.add_js_file("static/scripts/matomo.js")
    # Fonts (Poppins, Nunito Sans) are self-hosted via
    # assets/styles/fonts/_fonts.scss — no external Google Fonts needed.
    #     activate_extensions(app, add_extensions)

    # Video directive
    # app.add_directive("video", Video)
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
