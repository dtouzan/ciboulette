"""
class anglespectrum skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-30"
__version__= "1.0.0"

# user mods
from ciboulette.skychart import compoments

class setspectrum(compoments.compoment):
        """
        angle base for skychart server
        """

        def __init__(self, host='localhost', port=3292):
            
            super(setspectrum, self).__init__(host, port)
            self.number = 10
            self.width = 1.0
            self.height = 250.0
            self.angle = 0.0
            self.offset = 125.0

        def coverage(self, spectrumcoverage=9688, dispersion=2.4, camerapixel=1.55, instrumentfocal=85):
            # spectrumcoverage with Rspec value
            # dispersion with Rspec value
            value = 0
            #value = (((spectrumcoverage / dispersion) / 2) * ((camerapixel * 206) / instrumentfocal)) /60
            return value
    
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
            if 0 <= height <= 1000:
                self.height = height
                self.update()
            else:
                height = 0


        def setnumber(self, number=10):
            '''
            Update number [10..20]
            '''
            if number < 10 :
                self.number = 10
            else:
                self.number = number
                self.update()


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
            if 1 <= width <= 3:
                self.width = width
                self.update()
            else:
                width = 1


        def show(self):
            self.showrectangle(str(self.number))


        def update(self):
            values = str(self.number) + " " + str(self.width) + " " + str(self.height) + " " + str(self.angle) + " " + str(self.offset)
            self.setrectangle(values)
            self.show()
               
                              