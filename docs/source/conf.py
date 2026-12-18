# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
import json
import os

# -- Build numbers -----------------------------------------------------------

# builds.json is the single source of truth for the current (released) and
# in-development build numbers. rdd-gen.yml reads the same file.
_SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_SOURCE_DIR, 'builds.json'), encoding='utf-8') as _f:
    _builds = json.load(_f)
CURRENT_BUILD = _builds['current']
IN_DEV_BUILD = _builds['in_dev']

_RDD_PLACEHOLDER = """\
======================================================================
Requirements & Delivery Document (Build {build}, in development)
======================================================================

The RDD for Build {build} is generated weekly from closed issues labeled
``B{build}`` and will appear here once the first issues are closed.
"""


def _ensure_in_dev_rdd(app, config):
    """Create a placeholder RDD for the in-dev build if none exists yet.

    Sphinx drops toctree entries whose document does not exist, so this keeps
    the "Latest In-Dev Software RDD" link on the releases page valid before the
    first RDD is generated. rdd-gen.yml overwrites the placeholder.
    """
    rdd_dir = os.path.join(app.srcdir, 'releases', IN_DEV_BUILD)
    rdd_path = os.path.join(rdd_dir, 'rdd.rst')
    if not os.path.exists(rdd_path):
        os.makedirs(rdd_dir, exist_ok=True)
        with open(rdd_path, 'w', encoding='utf-8') as f:
            f.write(_RDD_PLACEHOLDER.format(build=IN_DEV_BUILD))


def _version_key(name):
    return tuple(int(part) for part in name.split('.'))


def _past_releases_toctree_entries(srcdir):
    """Toctree entries for every released build except the current one."""
    names = []
    for entry in os.listdir(os.path.join(srcdir, 'releases')):
        if (entry in (CURRENT_BUILD, IN_DEV_BUILD) or 'SNAPSHOT' in entry
                or not os.path.exists(os.path.join(srcdir, 'releases', entry, 'index.rst'))):
            continue
        names.append(entry)
    return '\n'.join('    %s <%s/index>' % (name, name)
                     for name in sorted(names, key=_version_key))


def _fill_build_tokens(app, docname, source):
    """Replace build tokens in the pages whose toctrees cannot read variables."""
    if docname not in ('index', 'releases/releases'):
        return
    text = source[0]
    text = text.replace('{{current_build}}', CURRENT_BUILD)
    text = text.replace('{{in_dev_build}}', IN_DEV_BUILD)
    text = text.replace('{{past_releases}}', _past_releases_toctree_entries(app.srcdir))
    source[0] = text


_REDIRECT_PAGE = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting...</title>
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
</head>
<body><p>Redirecting to <a href="{target}">{target}</a>.</p></body>
</html>
"""

_ROADMAP_URL = 'https://github.com/orgs/NASA-PDS/projects/34/views/1'

# releases/current/<page> redirects to releases/<build>/<page>.
_CURRENT_REDIRECTS = {
    'index.html': CURRENT_BUILD,
    'plan.html': IN_DEV_BUILD,
    'rdd.html': CURRENT_BUILD,
}


def _write_current_redirects(app, exception):
    """Write releases/current/* redirect pages (Pages artifacts cannot hold symlinks)."""
    if exception is not None:
        return
    # The in-dev build's plan page redirects to the roadmap project board.
    plan_path = os.path.join(app.outdir, 'releases', IN_DEV_BUILD, 'plan.html')
    if not os.path.exists(plan_path):
        os.makedirs(os.path.dirname(plan_path), exist_ok=True)
        with open(plan_path, 'w', encoding='utf-8') as f:
            f.write(_REDIRECT_PAGE.format(target=_ROADMAP_URL))
    out_dir = os.path.join(app.outdir, 'releases', 'current')
    os.makedirs(out_dir, exist_ok=True)
    for page, build in _CURRENT_REDIRECTS.items():
        with open(os.path.join(out_dir, page), 'w', encoding='utf-8') as f:
            f.write(_REDIRECT_PAGE.format(target='../%s/%s' % (build, page)))


def setup(app):
    app.connect('config-inited', _ensure_in_dev_rdd)
    app.connect('source-read', _fill_build_tokens)
    app.connect('build-finished', _write_current_redirects)


# -- Project information -----------------------------------------------------

project = 'NASA PDS Software'
copyright = '2020-2026 California Institute of Technology'
author = 'NASA Planetary Data System'
release = 'B' + CURRENT_BUILD
version = 'B' + CURRENT_BUILD


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.doctest',
    'sphinx.ext.todo',
    'sphinx.ext.viewcode',
    'sphinx.ext.githubpages',
    'sphinx.ext.autosummary',
    'sphinx_rtd_theme',
    'sphinxemoji.sphinxemoji'
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

# Files copied as-is into the output root: release PDFs, redirect pages, and
# legacy pages that have no Sphinx source.
html_extra_path = ['_extra']

# -- Read the docs config -------

html_logo = '_static/images/PDS_Planets.png'

html_context = {
    'display_github': True,
    "github_user": "nasa-pds",
    "github_repo": "nasa-pds.github.io",
    "github_version": "main/docs/source/"
}

html_css_files = [
    'theme_overrides.css',
]

html_theme_options = {
    'canonical_url': '',
    'logo_only': False,
    'display_version': True,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': False,
    # Toc options
    'collapse_navigation': True,
    'sticky_navigation': True,
    'navigation_depth': 4,
    'includehidden': True,
    'titles_only': False,
    'analytics_id': 'G-Q1K210DS5W',  # Google Analytics 4 tracking ID
    'analytics_anonymize_ip': False
}

