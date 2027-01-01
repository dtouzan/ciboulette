"""
class camera skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-30"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import tools

class setcamera(tools.settool):
        """
        Camera base for skychart server
        """

        def __init__(self, host='localhost', port=3292, number=5):
            
            super(setcamera, self).__init__(host, port)
            self.setnumber(number)
            self.width = 250.0
            self.height = 188.0
            self.angle = 0.0
            self.offset = 0.0
            self.update()

   
