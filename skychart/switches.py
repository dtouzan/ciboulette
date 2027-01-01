"""
class switches skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import components

class setswitch:

    def __init__(self, components=[]):

        self.switches = components
        self.available = False
        self.show()

    def get(self):
        for element in self.switches:
            print(element.get())
        
    
    def setangle(self, angle=0):
        '''
        Update angle of switches and draw on skychart with SETRECTANGLE command
        '''
        if 0 <= angle <= 360:
            for element in self.switches:
                element.setangle(angle)
            self.show()
        else:
            angle = 0


    def show(self):
        values = ''
        for element in self.switches:
                values = values + ',' + str(element.getnumber())
        tool = components.component()
        tool.showrectangle(values)
