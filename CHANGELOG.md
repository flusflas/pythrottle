# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.2](https://github.com/flusflas/pythrottle/releases/tag/v0.1.2) - 2026-12-22
### Changed
- Project metadata moved to `pyproject.toml` (PEP 621); `setup.py` removed.
- Development environment managed with [uv](https://docs.astral.sh/uv/) (`uv.lock`); `Pipfile`/`Pipfile.lock` removed.
- **Minimum supported Python version is now 3.10.** Python 3.6-3.9 are no longer supported.
- Supported Python versions: 3.10, 3.11, 3.12, 3.13 and 3.14.
- Continuous integration moved from Travis CI to GitHub Actions (tests, lint and docs).
- Publishing to PyPI is done by a GitHub Actions workflow using trusted publishing.
- Tests use pytest-asyncio's `loop_factory` hook instead of a global `uvloop.install()`.

### Fixed
- Dependency vulnerabilities reported by Dependabot (all of them were in development/documentation
  dependencies; the published package has no runtime dependencies). Among others: urllib3, requests,
  certifi, idna, Jinja2, Pygments, docutils, pytest, babel, future, py, zipp.
- Sphinx documentation builds again when run from any directory, without warnings.

## [0.1.1](https://github.com/flusflas/pythrottle/releases/tag/v0.1.1) - 2020-04-04
### Added
- PyPI, Python versions and documentation badges.
- Update Sphinx documentation.

## [0.1.0](https://github.com/flusflas/pythrottle/releases/tag/v0.1.0) - 2020-04-04
### Added
- First version. Changelog started.
- `throttle` and `rate_meter` modules.
- Sphinx documentation
- Continuous integration testing with Travis CI.
