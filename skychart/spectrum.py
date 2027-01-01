"""
class spectrum skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-30"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import tools

class setspectrum(tools.settool):
        """
        Spectrum for skychart server
        """

        def __init__(self, host='localhost', port=3292, number=5):
            
            super(setspectrum, self).__init__(host, port)
            self.setnumber(number)
            self.width = 1.0
            self.height = 250.0
            self.angle = 0.0
            self.offset = 125.0

        def coverage(self, spectrumcoverage=9688, dispersion=2.4):
            # spectrumcoverage with Rspec value
            # dispersion with Rspec value
            value = 0
            #value = (((spectrumcoverage / dispersion) / 2) * ((camerapixel * 206) / instrumentfocal)) /60
            return value
    
                              