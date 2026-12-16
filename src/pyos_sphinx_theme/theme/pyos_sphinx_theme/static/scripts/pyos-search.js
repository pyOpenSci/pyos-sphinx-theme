/**
 * pyOpenSci search: Algolia InstantSearch in a <dialog>.
 *
 * Ported from pyopensci.github.io (themes/clean-hugo/static/js/search.js and
 * algolia-search.js) so every guide has the same search as the website.
 * Settings come from data-* attributes on the dialog
 * (templates/pyos-search.html). The Algolia scripts load the first time
 * someone opens search, so pages that never use it don't pay for it.
 */
(function () {
  "use strict";

  /* Exact versions, with hashes: update both together. */
  const SCRIPTS = [
    {
      src: "https://cdn.jsdelivr.net/npm/algoliasearch@4.27.0/dist/algoliasearch-lite.umd.js",
      integrity: "sha384-0kTwcIjUR61sq1D+CH7SV6L5HwGLeQBnjl4aafugtXFn5laVgX1H0+sNVRztxT6C",
    },
    {
      src: "https://cdn.jsdelivr.net/npm/instantsearch.js@4.125.0/dist/instantsearch.production.min.js",
      integrity: "sha384-IXolcyvt3eCmh+It0QKXAJECY6xagfes9AtfiH9bVOLv5TlsHWgmNzJ1/EvIydPu",
    },
  ];

  /* URL path fragments -> result labels (first match wins). Keep in sync
   * with TAG_RULES in the website's algolia-search.js. */
  const TAG_RULES = [
    {
      paths: ["python-package-guide/tutorials/", "/lessons/"],
      label: "Tutorial",
    },
    {
      paths: ["/python-package-guide/", "/packaging-guide/"],
      label: "Packaging Guide",
    },
    { paths: ["/software-peer-review/"], label: "Peer Review Guide" },
    { paths: ["/handbook/"], label: "Handbook" },
    { paths: ["/metrics/"], label: "Metrics" },
    { paths: ["/events/", "/event/"], label: "Event" },
    { paths: ["/blog/", "/posts/"], label: "Blog" },
    { paths: ["/docs/", "/guide/"], label: "Docs" },
  ];

  /* Which pages come first when several match. Higher numbers win; a section
   * that isn't listed scores 0. This only changes the order, so nothing is
   * hidden. The Algolia crawler sets `section` on each page from its URL, and
   * sorts events by date: upcoming, recent (last 12 months) or past. */
  const SECTION_SCORES = {
    tutorial: 7,
    guide: 6,
    website: 5,
    handbook: 5,
    blog: 4,
    "event-upcoming": 3,
    event: 2, // the events list page
    "event-recent": 2,
    "event-past": 1,
    metrics: 0,
  };

  /* Events move to the top, newest first, when someone searches for one. */
  const EVENT_SCORES = {
    ...SECTION_SCORES,
    "event-upcoming": 11,
    event: 10,
    "event-recent": 9,
    "event-past": 8,
  };
  const EVENT_WORDS =
    /\b(events?|trainings?|workshops?|webinars?|courses?|sprints?|conferences?|talks?|keynotes?|meetups?|scipy|pycon|europython)\b/i;

  function getOptionalFilters(query) {
    const scores = EVENT_WORDS.test(query || "") ? EVENT_SCORES : SECTION_SCORES;
    return Object.entries(scores)
      .filter(([, score]) => score > 0)
      .map(([section, score]) => `section:${section}<score=${score}>`);
  }

  /* Adds the section scores to every search. */
  function withSectionRanking(client) {
    return {
      ...client,
      search: (requests) =>
        client.search(
          requests.map((request) => ({
            ...request,
            params: {
              ...request.params,
              optionalFilters: getOptionalFilters(request.params?.query),
            },
          })),
        ),
    };
  }

  function getTag(url) {
    const lower = url.toLowerCase();
    const rule = TAG_RULES.find(({ paths }) =>
      paths.some((path) => lower.includes(path)),
    );
    return rule ? rule.label : "Website";
  }

  function loadScript({ src, integrity }) {
    return new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = src;
      script.integrity = integrity;
      script.crossOrigin = "anonymous";
      script.onload = resolve;
      script.onerror = () => {
        script.remove();
        reject(new Error(`Could not load ${src}`));
      };
      document.head.appendChild(script);
    });
  }

  /* First attribute that has text, e.g. "hierarchy.lvl1". */
  function firstAttribute(hit, attributes) {
    return attributes.find((attribute) =>
      attribute.split(".").reduce((value, key) => value && value[key], hit),
    );
  }

  /* html and components.Highlight escape the indexed text for us. */
  function renderHit(hit, { html, components }) {
    const title = firstAttribute(hit, [
      "title",
      "hierarchy.lvl1",
      "hierarchy.lvl0",
    ]);
    const snippet = firstAttribute(hit, [
      "content",
      "hierarchy.lvl2",
      "hierarchy.lvl1",
    ]);
    return html`<div class="pyos-search__result">
      <span class="pyos-search__tag">${getTag(hit.url)}</span>
      <a class="pyos-search__result-title" href="${hit.url}"
        >${title ? components.Highlight({ hit, attribute: title }) : hit.url}</a
      >
      ${snippet &&
      html`<div class="pyos-search__snippet">
        ${components.Highlight({ hit, attribute: snippet })}
      </div>`}
    </div>`;
  }

  function startSearch(dialog) {
    const { appId, apiKey, indexName, placeholder, noResults } = dialog.dataset;
    const search = window.instantsearch({
      indexName,
      searchClient: withSectionRanking(window.algoliasearch(appId, apiKey)),
    });
    search.addWidgets([
      window.instantsearch.widgets.searchBox({
        container: dialog.querySelector(".pyos-search__box"),
        placeholder,
        showLoadingIndicator: false,
      }),
      window.instantsearch.widgets.hits({
        container: dialog.querySelector(".pyos-search__hits"),
        templates: { item: renderHit, empty: noResults },
      }),
    ]);
    search.start();
  }

  function setup() {
    const dialog = document.getElementById("pyos-search-dialog");
    if (!dialog) {
      return;
    }
    const loading = dialog.querySelector(".pyos-search__loading");
    const error = dialog.querySelector(".pyos-search__error");
    let state = "idle";

    function focusInput() {
      const input = dialog.querySelector("input[type='search']");
      if (input) {
        input.focus();
        input.select();
      }
    }

    async function load() {
      if (state !== "idle") {
        return;
      }
      state = "loading";
      loading.hidden = false;
      error.hidden = true;
      try {
        for (const script of SCRIPTS) {
          await loadScript(script);
        }
        startSearch(dialog);
        state = "ready";
        if (dialog.open) {
          focusInput();
        }
      } catch (err) {
        console.error("[pyOpenSci search]", err);
        state = "idle"; // try again next time search is opened
        error.hidden = false;
      }
      loading.hidden = true;
    }

    function open() {
      dialog.showModal(); // also traps focus
      load();
      focusInput();
    }

    /* PyData's own handlers for these do nothing when its dialog is absent. */
    document.querySelectorAll(".search-button__button").forEach((button) => {
      button.addEventListener("click", open);
    });

    dialog
      .querySelector(".pyos-search__close")
      .addEventListener("click", () => dialog.close());

    /* Browsers use the first Escape to clear a search field. Close instead,
     * as the website does. */
    dialog.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        event.preventDefault();
        dialog.close();
      }
    });

    /* A result can be a heading on the page we're already on. */
    dialog.addEventListener("click", (event) => {
      if (event.target.closest(".pyos-search__result-title")) {
        dialog.close();
      }
    });

    /* Same shortcut as PyData: Cmd + K on a Mac, Ctrl + K elsewhere. */
    const isMac = /^(Mac|iPhone)/.test(navigator.platform);
    window.addEventListener("keydown", (event) => {
      const modifier = isMac
        ? event.metaKey && !event.ctrlKey
        : event.ctrlKey && !event.metaKey;
      if (
        modifier &&
        !event.shiftKey &&
        !event.altKey &&
        event.key.toLowerCase() === "k"
      ) {
        event.preventDefault();
        if (dialog.open) {
          dialog.close();
        } else {
          open();
        }
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", setup);
  } else {
    setup();
  }
})();
