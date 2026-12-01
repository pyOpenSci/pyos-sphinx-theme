# Showcase

## Admonitions

```{note} hi
This is a note.
```

```{warning} hi
This is a warning.
```

```{tip} hi
This is a tip.
```

```{admonition} hi
This is an admonition.
```

```{seealso} hi
This is a seealso.
```

## Tables

A `pyos-table` header uses the brand color. The first column below is a stub, so its cells stay a lighter tint.

```{list-table}
:header-rows: 1
:stub-columns: 1
:class: pyos-table
:widths: 28 22 50

* - Package
  - Status
  - What it covers
* - movingpandas
  - Accepted
  - Movement data
* - pyrolite
  - Accepted
  - Geochemistry
* - earthpy
  - Accepted
  - Spatial raster workflows
```

A header-only table, with no stub column:

```{list-table}
:header-rows: 1
:class: pyos-table
:widths: 40 60

* - Role
  - What they do
* - Editor
  - Guides the review
* - Reviewer
  - Tests the package and reads the docs
* - Author
  - Responds to review comments
```

A plain Markdown table still picks up the shared border and padding:

| Font | Used for |
| --- | --- |
| Poppins | Headings |
| Nunito Sans | Body text |

## Images

```{figure} _static/images/pyopensci-logo-package-guide.png
---
name: pyopensci-logo-package-guide
width: 80%
alt: This is a logo.
---
This is a logo.
```
