# Develop this theme

## Theme build system

This theme uses the [`sphinx-theme-builder` tool](https://github.com/pradyunsg/sphinx-theme-builder), which is a helper tool for automatically compiling Sphinx theme assets.
This will download a local copy of NodeJS and build the theme's assets with the environment specified in `package.json`.

## Theme structure

This theme follows the [`sphinx-theme-builder` filesystem layout](https://sphinx-theme-builder.readthedocs.io/en/latest/filesystem-layout.html).

## Create a new development environment

This repository pins **Python 3.12** via `.python-version`.
[uv](https://docs.astral.sh/uv/) reads that pin and creates the environment.
[Nox](https://nox.thea.codes/) runs the docs build inside it.

### Install uv

Follow the [uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/),
then open a new terminal and run `uv --version` to confirm it is available.

### Clone the repository

```bash
git clone https://github.com/pyOpenSci/pyos-sphinx-theme.git
cd pyos-sphinx-theme
```

## Build the theme locally

Nox creates a local environment in a `.nox` folder, installs this theme, and
builds the documentation (as specified in `noxfile.py`). Output is in
`_build/html`.

Build once:

```console
uv run nox -s docs
```

Build with a live-reload server that rebuilds when you change files:

```console
uv run nox -s docs-live
```

To force Nox to recreate the session environment and reinstall its dependencies:

```console
uv run nox --no-reuse-existing-virtualenvs -s docs
```

## Run the tests

Run the template and Sphinx integration tests:

```console
uv run nox -s tests
```

See [tests/README.md](https://github.com/pyOpenSci/pyos-sphinx-theme/blob/main/tests/README.md)
for instructions on previewing the language selector and validating its responsive behavior.

## Build the package locally

`sphinx-theme-builder` is the build backend. Hatch runs that backend
and writes the sdist and wheel to `dist/`.

```bash
hatch build
```

## Make a release

Currently to create a release you have to update the version by hand in `src/pyos_sphinx_theme/__init__.py`:

```python
__version__ = "0.3"
```

`sphinx-theme-builder` reads that file assignment as the version in plain string format.
 `project.dynamic = ["version"]` in `pyproject.toml`
is required so the builder takes the version from this string. The same
value is what Sphinx reports and what these docs show.

Publishing a GitHub release starts the publish workflow. The tag should
match `__version__`, such as `v0.3` for `"0.3"`.

1. Update `__version__` and merge that change to `main`.
2. Publish a GitHub release with the matching tag.
3. Approve the deploy by opening the `publish-pypi.yml` run in the GitHub Actions
   tab and approve the `pypi` environment.

Publishing the release runs `.github/workflows/publish-pypi.yml`:

* The `build` job uses the `build` environment. It checks out the repo,
  sets up Python 3.12, and runs `hatch build`. Hatch is installed on
  that Python because a newer default breaks `sphinx-theme-builder`.
* The `publish` job uses the protected `pypi` environment. That
  environment is the trusted publisher for this package on PyPI. A
  core maintainer has to approve it before the job uploads `dist/`.
  The upload runs only for a published release in the pyOpenSci
  repository.
* The workflow then attaches the built files to the GitHub release. TODO: i think we can update this as the newer action integrates sigstore directly and it's used in pyosmeta.

A push to `main` builds the package in that workflow and stops before
publish. Pull requests also run `hatch build` in CI and keep the result
as a short-lived artifact.

## Maintain npm dependencies

We use `sass` (via `package.json`) to compile theme CSS. GitHub Dependabot
watches the npm lockfile and opens PRs when updates or security fixes are
available. You can also refresh dependencies locally when alerts appear on
push or in the Dependabot alerts tab.

```bash
# Bump the direct dependency and refresh package-lock.json
npm install sass@latest

# Confirm transitive packages are patched, then rebuild CSS
npm audit
npm run build
```

Commit both `package.json` and `package-lock.json` (and any rebuilt CSS under
`src/pyos_sphinx_theme/theme/` if the build changed tracked files).

If `npm audit` still reports issues after updating `sass`, pin patched
transitive versions with an `overrides` block in `package.json`, then run
`npm install` again.
