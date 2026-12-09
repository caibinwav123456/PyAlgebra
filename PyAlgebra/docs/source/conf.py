# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os
import sys
sys.path.insert(0, os.path.abspath('../..'))

project = 'Algebra CAS Kernel'
copyright = '2026, Abel Tsai'
author = 'Abel Tsai'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

suppress_warnings = [
    'ref.python',
]

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

add_module_names = False
python_use_unqualified_type_names = True
modindex_common_prefix = ['algebra.']
python_maximum_signature_line_length = 72
autodoc_preserve_defaults = True
toc_object_entries = False

autodoc_default_options = {
    'members': True,
    'private-members': True,
    'special-members': '__add__, __sub__, __mul__, __truediv__, __divmod__, __neg__, __eq__, __bool__',
    'exclude-members': '_abc_impl, _generate_next_value_, _promote_matrix, _fallback_matrix, _LUT, _MODULE_MAP, _INTEGER_LOOKUP_BUS',
}


templates_path = ['_templates']
exclude_patterns = ['modules.rst']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

def format_contract_docstrings(app, what, name, obj, options, lines):
    tags = (
        'Why:', 'Invariant:', 'Optimization:', 'Performance:',
        'Contract:', 'Returns:', '[C++ Migration Note]:',
    )
    new_lines = []
    for line in lines:
        stripped = line.strip()
        matched = False
        for tag in tags:
            if stripped.startswith(tag):
                indent = line[:len(line) - len(line.lstrip())]
                rest = stripped[len(tag):].strip()
                new_lines.append('')
                new_lines.append(f'{indent}**{tag}** {rest}')
                matched = True
                break
        if not matched:
            new_lines.append(line)
    lines[:] = new_lines

def setup(app):
    app.connect('autodoc-process-docstring', format_contract_docstrings)

# -- Options for Latex output -------------------------------------------------

latex_engine = 'xelatex'

latex_elements = {
    'papersize': 'a4paper',
    'pointsize': '10pt',
    'extraclassoptions': 'openany,oneside',
    'geometry': r'\usepackage[left=2.0cm, right=2.0cm, top=2.2cm, bottom=2.2cm]{geometry}',
    'tableofcontents': r'\setcounter{tocdepth}{2}\tableofcontents',
    'fontpkg': r'''
        \setmainfont{TeX Gyre Pagella}
        \setsansfont{TeX Gyre Heros}
        \setmonofont[Scale=0.90]{Consolas}
    ''',
    'fncychap': r'\usepackage[Sonny]{fncychap}',
    'preamble': r'''
        \renewcommand{\sphinxparam}[1]{\texttt{\upshape #1}}
        \renewcommand{\sphinxoptional}[1]{\texttt{\upshape [#1]}}
        \addto\captionsenglish{\renewcommand{\indexname}{General Symbol Index}}
        \setlength{\parskip}{5pt}
    ''',
}
