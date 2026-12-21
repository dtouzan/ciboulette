"""
class mast widgets collection
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

# Globals mods
import ipywidgets as widgets

# Interfaces init
data_collections = ("galaxies: BL Lacertae objects",
                  "galaxies: bulges",
                  "galaxies: clusters",
                  "galaxies: distances and redshifts",
                  "galaxies: dwarf",
                  "galaxies: elliptical and lenticular, cD",
                  "galaxies: halos",
                  "galaxies: irregular",
                  "galaxies: ISM",
                  "galaxies: jets",
                  "galaxies: Local Group",
                  "galaxies: Magellanic Clouds",
                  "galaxies: nuclei",
                  "galaxies: peculiar",
                  "galaxies: photometry",
                  "galaxies: quasars",
                  "galaxies: Seyfert",
                  "galaxies: spiral",
                  "galaxies: star clusters",
                  "galaxies: starburst",
                  "galaxies: stars clusters: individual",
                  "galaxies: stellar content",
                  "ISM: clouds",
                  "ISM: Herbig-Haro objects",
                  "ISM: HII regions",
                  "ISM: jets and outflows",
                  "ISM: planetary nebulae",
                  "ISM: supernova remnants",
                  "solar: system: comets",
                  "solar: system: minor planets, asteroids",
                  "solar: system: near earth objects",
                  "solar: system: Oort cloud",
                  "stars: binaries",
                  "stars: globular clusters",
                  "stars: novae, cataclysmic variables",
                  "stars: open clusters and associations",
                  "stars: pulsars",
                  "stars: Solar type",
                  "stars: supergiants",
                  "stars: supernovae",
                  "stars: variables",
                  "stars: Wolf-Rayet",
                  "Galaxy: bulge",
                  "Galaxy: center",
                  "Galaxy: disk",
                  "Galaxy: general",
                  "Galaxy: globular clusters: general",
                  "Galaxy: globular clusters: individual",
                  "Galaxy: halo",
                  "Galaxy: HII structure",
                  "Galaxy: nucleus",
                  "Galaxy: open clusters and associations",
                  "Galaxy: structure",)

# Observation Collections
collections = data_collections
widget_collection = widgets.Dropdown(options=[(value, i+1) for i, value in enumerate(collections)], value=36, description='Collection:', style={"description_width": "initial"}, layout=widgets.Layout(width='30%'))
