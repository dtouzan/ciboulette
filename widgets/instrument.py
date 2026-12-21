"""
class mast widgets instrument
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

# Globals mods
import ipywidgets as widgets

# Interfaces init
data_instruments = ( "MBIH: Objectif 200mm F/3.5 | Ha | IMX585",
                     "MBIL: Objectif 200mm F/3.5 | UV/IRCut | IMX585",
                     "MBIO: Objectif 200mm F/3.5 | OIII | IMX585",
                     "MBIS: Objectif 200mm F/3.5 | SII | IMX585",
                     "SA200: Objectif 85mm F/4.5 | SA200 | No | IMX477",
                     "SACLS: Objectif 85mm F/4.5 | SA200 | CLS | IMX477",
                     "SAHap: Objectif 85mm F/4.5 | SA200 | Ha | IMX477",
                     "SALum: Objectif 85mm F/4.5 | SA200 | UV/IRCut | IMX477",
                     "WFMB: Objectif 85mm F/2 | L-PRO | IMX477",
                     "WFPI: Objectif 85mm F/2.8 | G | IMX477",)

# Observation Instrument
instruments = data_instruments
widget_instrument = widgets.Dropdown(options=[(value, i+1) for i, value in enumerate(instruments)], value=1, description='Instrument:', style={"description_width": "initial"}, layout=widgets.Layout(width='30%'))
