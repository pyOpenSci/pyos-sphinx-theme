# Develop this theme

## Theme build system

This theme uses the [`sphinx-theme-builder` tool](https://github.com/pradyunsg/sphinx-theme-builder), which is a helper tool for automatically compiling Sphinx theme assets.
This will download a local copy of NodeJS and build the theme's assets with the environment specified in `package.json`.

## Theme structure

This theme follows the [`sphinx-theme-builder` filesystem layout](https://sphinx-theme-builder.readthedocs.io/en/latest/filesystem-layout.html).

## Create a new development environment

<<<<<<< HEAD
This repository pins **Python 3.12** via `.python-version`.
[uv](https://docs.astral.sh/uv/) reads that pin and creates the environment.
[Nox](https://nox.thea.codes/) runs the docs build inside it.

### Install uv
=======
This repository pins **Python 3.12** via `.python-version`. Use 3.12
locally so the theme build backend works as expected.

### Using Conda or Mamba

1. If you are a conda or mamba user, create a new environment
>>>>>>> 63d0ba8 (chore: update nox file to use uv backend and upgrade python)

Follow the [uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/),
then open a new terminal and run `uv --version` to confirm it is available.

<<<<<<< HEAD
### Clone the repository
=======
```bash
mamba create -n pyos_sphinx python=3.12
mamba activate pyos_sphinx
```

### Create a venv with Python 3.12

Alternatively you could create a venv environment.
To create a virtual environment named my_env, run:

```bash
python3.12 -m venv my_env
# Activate on mac / linux
source my_env/bin/activate
```

### Clone the repository

To develop this theme locally, clone the repository and install the
dependencies:
>>>>>>> 63d0ba8 (chore: update nox file to use uv backend and upgrade python)

```bash
git clone https://github.com/pyOpenSci/pyos-sphinx-theme.git
cd pyos-sphinx-theme
```

## Build the theme locally

<<<<<<< HEAD
Nox creates a local environment in a `.nox` folder, installs this theme, and
builds the documentation (as specified in `noxfile.py`). Output is in
`_build/html`.

Build once:
=======
You can build the documentation for this theme to preview it.
The easiest way to build the documentation in this repository is to use [the `nox` automation tool](https://nox.thea.codes/), a tool for quickly building environments and running commands within them.
This ensures that your environment has all the dependencies needed to build the documentation.
Nox sessions use the `uv` backend when `uv` is installed (faster env creation and installs).

To do so, follow these steps:

1. Install `nox` using either pip, pipx, or uv.
>>>>>>> 63d0ba8 (chore: update nox file to use uv backend and upgrade python)

```console
uv run nox -s docs
```

Build with a live-reload server that rebuilds when you change files:

```console
uv run nox -s docs-live
```

<<<<<<< HEAD
To force Nox to reinstall session dependencies, pass `-r`:
=======
or, with uv (uses the Python 3.12 pin automatically):

```console
uv run nox -s docs
```

2. Build the documentation once:
>>>>>>> 63d0ba8 (chore: update nox file to use uv backend and upgrade python)

```console
uv run nox -s docs -- -r
```

<<<<<<< HEAD
## Build the package locally

`sphinx-theme-builder` is the build backend. Hatch runs that backend
and writes the sdist and wheel to `dist/`.
=======
This should create a local environment in a `.nox` folder, build the documentation (as specified in the `noxfile.py` configuration), and the output will be in `_build/html`.

To build with a live-reload server that rebuilds when you change files:

```console
uv run nox -s docs-live
```

or, if `nox` is already on your PATH:

```console
nox -s docs-live
```

## Publish and release workflow

To build the theme's distribution files run:
>>>>>>> 63d0ba8 (chore: update nox file to use uv backend and upgrade python)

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
