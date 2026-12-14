"""Настройки Sphinx для документации игры «Светлячок»."""

import os
import sys

sys.path.insert(0, os.path.abspath(".."))

project = "Светлячок"
author = "Команда «Светлячок»"
language = "ru"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

autodoc_member_order = "bysource"
html_theme = "alabaster"
