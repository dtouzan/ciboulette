"""
class spectrum filter L skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-30"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import spectrum

class setspectrum(spectrum.setspectrum):
        """
        Instrument SA200 UVIRcut objectif 85mm
        Angle define with cmos shoot angle 358, height 75, offset 145           
        """

        def __init__(self, host='localhost', port=3292, number=5):
            
            super(setspectrum, self).__init__(host, port, number)      
            self.height = 75.0
            self.angle = 358.0
            self.offset = 145.0
            self.update()

