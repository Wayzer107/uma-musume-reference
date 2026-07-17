project = "Uma Musume Reference"

extensions = ["myst_parser"]
source_suffix = {".md": "markdown"}
exclude_patterns = ["superpowers"]

html_theme = "sphinx_rtd_theme"
html_theme_options = {
    "collapse_navigation": False,
    "sticky_navigation": True,
    "navigation_depth": 4,
}
html_static_path = ["_static"]
html_css_files = ["custom.css"]
templates_path = ["_templates"]
