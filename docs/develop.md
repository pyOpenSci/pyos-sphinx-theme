# Develop this theme

## Theme build system

This theme uses the [`sphinx-theme-builder` tool](https://github.com/pradyunsg/sphinx-theme-builder), which is a helper tool for automatically compiling Sphinx theme assets.
This will download a local copy of NodeJS and build the theme's assets with the environment specified in `package.json`.

## Theme structure

This theme follows the [`sphinx-theme-builder` filesystem layout](https://sphinx-theme-builder.readthedocs.io/en/latest/filesystem-layout.html).

## Create a new development environment

### Using Conda or Mamba

1. If you are a conda or mamba user, create a new environment  

Note: Mamba is a faster alternative to `conda`.

```bash
mamba create -n pyos_sphinx python=3.10
mamba activate pyos_sphinx
```

### 1.Create a venv Environment with Python 3.10

Alternatively you could create a venv environment.
To create a virtual environment named my_env, run:

```bash
python3.10 -m venv my_env
# Activate on mac / linux
source my_env/bin/activate
```

### 2. Clone the repository

To develop this theme locally, clone the repository and install the
dependencies:

```bash
git clone https://github.com/pyOpenSci/pyos-sphinx-theme.git
cd pyos-sphinx-theme
```

### Install the theme in editable mode with development dependencies

```
pip install -e ".[dev]"
```

## Build the theme locally

You can build the documentation for this theme to preview it.
The easiest way to build the documentation in this repository is to use [the `nox` automation tool](https://nox.thea.codes/), a tool for quickly building environments and running commands within them.
This ensures that your environment has all the dependencies needed to build the documentation.

To do so, follow these steps:

1. Install `nox` using either pip or pipx.

```console
pip install nox
```

or

```console
pipx install nox
```

1. Build the documentation:

```console
nox -s docs
```

This should create a local environment in a `.nox` folder, build the documentation (as specified in the `noxfile.py` configuration), and the output will be in `docs/_build/html`.

To build live documentation that updates when you update local files, run the following command:

```console
nox -s docs-live
```

## Publish and release workflow

This theme uses Hatch to build distribution files. Version numbers come from
git tags via `hatch-vcs` (same pattern as pyosMeta). Do not bump a version by
hand in source — create a git tag when you release.

### Build a local package

To build an `sdist` and wheel locally:

```bash
hatch build
```

Hatch writes the files to `dist/`. The version in those filenames comes from
the latest git tag, so fetch tags before building if you want an accurate
local version:

```bash
git fetch --tags
```

`hatch-vcs` may generate `src/pyos_sphinx_theme/_version.py` during the build.
Do not commit that file.

### Package versioning

We follow [semantic versioning](https://semver.org/):

* MAJOR — incompatible API or theme changes
* MINOR — backward-compatible features
* PATCH — backward-compatible bug fixes

### How to make a release to PyPI

The publish workflow builds on every push to `main` (to keep the distribution
valid) and publishes to PyPI only when you publish a GitHub Release.

1. Agree with other maintainers on the next version (for example `v0.4.0`).
2. Open a pull request that updates `CHANGELOG.md`:
   * Move unreleased items into Added / Fixed / Changed as needed
   * Add the version heading and date
   * List contributors with GitHub handles
3. Merge the changelog PR after review.
4. On GitHub, open **Releases** → **Draft a new release**. Create a tag with a
   leading `v` to match existing tags (for example `v0.4.0`). Paste the
   changelog section into the release body, or use **Generate release notes**.
5. Click **Publish release**. That starts
   `.github/workflows/publish-pypi.yml`, which builds the wheel and sdist.
6. Approve the deploy step if prompted. Publishing uses the GitHub `pypi`
   environment and PyPI trusted publishing. Only maintainers who can approve
   that environment can complete the deploy.

After approval, the theme is on PyPI and Sigstore signatures are attached to
the GitHub Release.

## Maintain npm dependencies

We use `sass` (via `package.json`) to compile theme CSS. GitHub Dependabot
watches the npm lockfile and opens PRs when updates or security fixes are
available. You can also refresh dependencies locally when alerts appear on
push or use the
[Dependabot alerts](https://github.com/pyOpenSci/pyos-sphinx-theme/security/dependabot)
tab.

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
