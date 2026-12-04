"""Projects page — content in `data/projects.json`.

The list of projects, their status, titles, overview and innovation text live
in `data/projects.json`, edited at admin.beanalogue.com. Only information
suitable for the public site belongs there: no research budget figures, grant
numbers, staff names or accounting classifications.
"""
from ._jsoncontent import projects as _projects_data

EN = _projects_data()["en"]
KO = _projects_data()["ko"]
