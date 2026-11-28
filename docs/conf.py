
"""Configuration de la documentation Sphinx."""

import os
import sys

sys.path.insert(0, os.path.abspath(".."))

project = "Bullet Journal Python"
author = "Rania Bousfiha, Kenza Halil, Hidaya"
release = "1.0"

extensions = ["sphinx.ext.autodoc"]

exclude_patterns = ["_build"]

html_theme = "alabaster"
