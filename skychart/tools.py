"""
class tools skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-30"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import components

class settool(components.component):
        """
        Tool base for skychart server
        """

        def __init__(self, host='localhost', port=3292):
            
            super(settool, self).__init__(host, port)
            self.number = 5
            self.width = 250.0
            self.height = 188.0
            self.angle = 0.0
            self.offset = 0.0

            
        def get(self):
            '''
            Return values
            '''
            values = str(self.number) + " " + str(self.width) + " " + str(self.height) + " " + str(self.angle) + " " + str(self.offset)
            return values


        def getangle(self):
            '''
            Return angle value
            '''
            return self.angle

    
        def getheight(self):
            '''
            Return height value
            '''
            return self.height

    
        def getnumber(self):
            '''
            Return number value
            '''
            return self.number


        def getoffset(self):
            '''
            Return offset value
            '''
            return self.offset


        def getwidth(self):
            '''
            Return width value
            '''
            return self.width


        def setangle(self, angle=0):
            '''
            Update angle and draw on skychart with SETRECTANGLE command
            '''
            if 0 <= angle <= 360:
                self.angle = angle
                self.update()
            else:
                angle = 0


        def setheight(self, height=0):
            '''
            Update height and draw on skychart with SETRECTANGLE command
            '''
            if 0 <= height <= 5000:
                self.height = height
                self.update()
            else:
                height = 0


        def setnumber(self, number=5):
            '''
            Update number [5..20]
            '''
            if number < 5 :
                self.number = 5
            else:
                self.number = number


        def setoffset(self, offset=0):
            '''
            Update offset and draw on skychart with SETRECTANGLE command
            '''
            if 0 <= offset <= 1000:
                self.offset = offset
                self.update()
            else:
                offset = 0


        def setwidth(self, width=0):
            '''
            Update width and draw on skychart with SETRECTANGLE command
            '''
            if 0 <= width <= 5000:
                self.width = width
                self.update()
            else:
                width = 0


        def show(self):
            self.showrectangle(str(self.number))


        def update(self):
            values = str(self.number) + " " + str(self.width) + " " + str(self.height) + " " + str(self.angle) + " " + str(self.offset)
            self.setrectangle(values)
            self.show()
               
                              