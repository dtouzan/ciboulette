"""
class mast widgets abstract
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

# Globals mods
import ipywidgets as widgets

# Observation Abstract
widget_abstract = widgets.Textarea(description='Abstract:', disabled=False, style={"description_width": "initial"}, layout=widgets.Layout(width='50%'))


