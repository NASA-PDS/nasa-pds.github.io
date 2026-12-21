# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repo Is

This is the source for the [NASA PDS Software Portal](https://nasa-pds.github.io) — a Sphinx-generated static site that documents PDS software builds, processes, and team information. `docs/source/` contains the RST/Markdown source. CI builds the site and deploys it to GitHub Pages (Settings > Pages > Source is "GitHub Actions"); no generated HTML is committed.

## Build Commands

```bash
# Install dependencies (use a virtualenv)
pip install -r requirements.txt

# Build HTML locally
cd docs && make html
# Output goes to docs/build/html/
```

## Architecture

**Single source tree:** everything published lives under `docs/source/`. Edit there.

- Sphinx pages (RST/Markdown) are built into the site.
- `docs/source/_extra/` is copied as-is into the site root (`html_extra_path`): release PDFs (`releases/<N>/`), plan redirect pages (`releases/<N>/plan.html`), legacy pages with no Sphinx source (`developer/`, `contribute/`, `pds-*/`, `images/`, `getting-started.html`), the Google verification file, and `.nojekyll`.
- `conf.py` generates the `releases/current/{index,plan,rdd}.html` redirects and the in-dev build's `plan.html` redirect at build time.

**Key source directories:**

- `docs/source/releases/` — Per-build software release catalogs. Each build has its own subdirectory (e.g., `16/`, `17/`). The `index.rst` in each is a large RST table of all PDS tools for that build, and `rdd.rst` is an auto-generated Requirements & Delivery Document.
- `docs/source/collaborate/` — Contribution guides, developer resources, OSS policy.
- `docs/source/support/` — Contact info, discipline node support pages.
- `docs/source/teams/` — PDS team descriptions (PDSEN operations, SWG, PMC).
- `docs/source/builds.json` — Current and in-development build numbers; read by `conf.py` and `rdd-gen.yml`. `docs/source/conf.py` — Sphinx config.
- `docs/source/index.rst` — Site root TOC; controls which toctrees appear in navigation.

**CI workflows (`.github/workflows/`):**

- `deploy.yml` — Builds the Sphinx site on pull requests (as a check, including that the non-Sphinx files are present) and on pushes to `main`, which also deploy to GitHub Pages.
- `rdd-gen.yml` — Runs weekly (Friday midnight); uses `pds-issues` CLI to generate `rdd.rst` for the current in-development build (`in_dev` in `builds.json`) and commits it to `main`, which triggers a deploy.

## Adding a New Build Release

1. Create `docs/source/releases/<N>/` with `index.rst` (software catalog table) and optionally `rdd.rst`.
2. Update `current` and `in_dev` in `docs/source/builds.json`. This is the only place build numbers are set: `conf.py` reads it for `release`/`version`, the "Current Release" link in `index.rst`, the "Upcoming" entries and the "Past Releases" list in `releases.rst` (every `releases/<N>/index.rst` except the current and in-dev builds), and `.github/workflows/rdd-gen.yml` reads it for the build to generate. The Sphinx build also creates a placeholder `rdd.rst` for the in-dev build so its link resolves.

## RDD Generation

The `pds-issues` CLI (from `lasso.issues`) generates RST release notes from closed GitHub issues tagged with a build label:

```bash
pds-issues --token <GITHUB_TOKEN> --format rst --issue_state closed --build B<N> --group-by-component
```

Output is `pdsen_issues.rst`; move it to `docs/source/releases/<N>/rdd.rst`.
