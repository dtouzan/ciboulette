"""
class compoments skychart
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

# Globals mods
import os
import time
import socket

class compoment:
    """
    Compoment base for skychart server
    """

    def __init__(self, host='localhost', port=3292):

        self.connected = False
        if port==0 :
           self.port = 3292
        else:
            self.host = host
            self.port = port
            self.data = ''
            self.socket = None
            
        if not self.connected:
            self.connect()
            
        
    def connect(self):
        # Connect to Skychart
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))
        response = self.socket.recv(1024)
        self.data = str(response.decode('utf-8'))
        self.connected = True

    
    def cdc_cmd(self, cmd="LISTCHART"):
        # function to send a command and wait for the response
        self._purgebuffer()
        self.socket.setblocking(1) 
        sending = cmd + "\x0D" + "\x0A"
        sending.encode('utf-8')
        sending_bytes = sending.encode('utf-8')
        self.socket.send(sending_bytes)
        time.sleep(1)
        response = '.\r\n'
        response = self.socket.recv(1024)
        self.data = str(response.decode('utf-8'))  
        if "Failed!" in str(response):
            return False
        else:
            return True


    def allsky(self):
        # function to send a command ALLSKY
        self.cdc_cmd("ALLSKY")
        return self.cdc_cmd("REDRAW")

    
    def cleanupmap(self):
        # function to send a command CLEANUPMAP
        return self.cdc_cmd("CLEANUPMAP")

    
    def getchartaqeqsys(self):
        # function to send a command GETCHARTEQSYS
        return self.cdc_cmd("GETCHARTEQSYS")
            

    def getcursor(self):
        # function to send a command GETCURSOR
        return self.cdc_cmd("GETCURSOR")

    
    def getdate(self):
        # function to send a command GETDATE
        return self.cdc_cmd("GETDATE")

    
    def getdec(self):
        # function to send a command GETDEC
        return self.cdc_cmd("GETDEC")


    def getfov(self):
        # function to send a command GETFOV
        return self.cdc_cmd("GETFOV")
    

    def getgrid(self):
        # function to send a command GETGRID
        return self.cdc_cmd("GETGRID")

        
    def getobs(self):
        # function to send a command GETOBS
        return self.cdc_cmd("GETOBS")


    def getproj(self):
        # function to send a command GETPROJ
        return self.cdc_cmd("GETPROJ")


    def getra(self):
        # function to send a command GETRA
        return self.cdc_cmd("GETRA")

    
    def getriseset(self):
        # function to send a command GETRISESET
        return self.cdc_cmd("GETRISESET")

    
    def getselectedobject(self):
        # function to send a command GETSELECTEDOBJECT
        return self.cdc_cmd("GETSELECTEDOBJECT")


    def gettz(self):
        # function to send a command GETTZ
        return self.cdc_cmd("GETTZ")


    def idcenter(self):
        # function to send a command IDCENTER
        return self.cdc_cmd("IDCENTER")


    def isavalable(self):
        # Find Failed! in data and return False if exist
        if "Failed!" in self.data:
            return False
        else:
            return True
            

    def listchart(self):
        # function to send a command LISTCHART
        return self.cdc_cmd("LISTCHART")


    def markcenteron(self):
        # function to send a command MARKCENTER ON
        self.cdc_cmd("MARKCENTER ON")
        return self.cdc_cmd("REDRAW")

    
    def markcenteroff(self):
        # function to send a command MARKCENTER OFF
        self.cdc_cmd("MARKCENTER OFF")
        return self.cdc_cmd("REDRAW")

  
    def redo(self):
        # function to send a command REDO
        self.cdc_cmd("REDO")
        return self.cdc_cmd("REDRAW")
    
        
    def resize(self, width=800, height=800):
        # function to send a command RESIZE
        size = str(width) + ' ' + str(height)
        self.cdc_cmd("RESIZE " + size)
        return self.cdc_cmd("REDRAW")

    
    def search(self, name="M76"):
        # function to send a command SEARCH
        return self.cdc_cmd("SEARCH " + name)


    def setconstboundaryoff(self):
        # function to send a command SETCONSTBOUNDARY OFF
        self.cdc_cmd("SETCONSTBOUNDARY OFF")
        return self.cdc_cmd("REDRAW")

    
    def setconstboundaryon(self):
        # function to send a command SETCONSTBOUNDARY ON
        self.cdc_cmd("SETCONSTBOUNDARY ON")
        return self.cdc_cmd("REDRAW")

    
    def setconstlineoff(self):
        # function to send a command SETCONSTLINE OFF
        self.cdc_cmd("SETCONSTLINE OFF")
        return self.cdc_cmd("REDRAW")

    
    def setconstlineon(self):
        # function to send a command SETCONSTLINE ON
        self.cdc_cmd("SETCONSTLINE ON")
        return self.cdc_cmd("REDRAW")


    def setdate(self, date='2027-01-01T22:00:00'):
        # function to send a command SETDATE yyyy-mm-ddThh:mm:ss
        self.cdc_cmd("SETDATE " + date)
        return self.cdc_cmd("REDRAW")


    def setfov(self, fov='05d00m00s'):
        # function to send a command SETFOV XXdXXmXXs
        data = fov
        self.cdc_cmd("SETFOV " + data)
        return self.cdc_cmd("REDRAW")
    

    def setgridnumoff(self):
        # function to send a command SETGRIDNUM OFF
        self.cdc_cmd("SETGRIDNUM OFF")
        return self.cdc_cmd("REDRAW")

    
    def setgridnumon(self):
        # function to send a command SETGRIDNUM ON
        self.cdc_cmd("SETGRIDNUM ON")
        return self.cdc_cmd("REDRAW")

    
    def setposition(self, ra="00h00m00s", dec='+00d00m00s'):
        # function to send a command SETRA and SETDEC
        cmd = "RA:" + ra
        self.cdc_cmd("SETRA " + cmd)
        cmd= "DEC:" + dec
        self.cdc_cmd("SETDEC " + cmd)
        return self.cdc_cmd("REDRAW")


    def setprojaltaz(self):
        # function to send a command SETPROJ ALTA
        self.cdc_cmd("SETPROJ ALTAZ")
        return self.cdc_cmd("REDRAW")
    
    
    def setprojequat(self):
        # function to send a command SETPROJ EQUAT
        self.cdc_cmd("SETPROJ EQUAT")
        return self.cdc_cmd("REDRAW")


    def setprojgalactic(self):
        # function to send a command SETPROJ GALACTIC
        self.cdc_cmd("SETPROJ GALACTIC")
        return self.cdc_cmd("REDRAW")


    def setprojecliptic(self):
        # function to send a command SETPROJ ECLIPTIC
        self.cdc_cmd("SETPROJ ECLIPTIC")
        return self.cdc_cmd("REDRAW")


    def setrectangleangle(self, values='10 1.00 250.00 0.00 125.00'):
        # function to send a command SETRECTANGLE num largeur hauteur rotation offset
        # default '10 2.00 250.00 0.00 125.00'
        # /!\ No check
        data = values
        self.cdc_cmd("SETRECTANGLE " + data)
        return self.cdc_cmd("REDRAW")

    
    def settz(self, tz='Europe/Paris'):
        # function to send a command SETTZ Etc
        # default 'Europe/Paris'
        # /!\ No check
        data = tz
        self.cdc_cmd("SETTZ " + data)
        return self.cdc_cmd("REDRAW")
        
    
    def settzutc(self):
        # function to send a command SETTZ UTC
        self.cdc_cmd("SETTZ UTC")
        return self.cdc_cmd("REDRAW")

    
    def setzenith(self):
        # function to send a command SETZENITH
        self.cdc_cmd("SETZENITH")
        return self.cdc_cmd("REDRAW")

    
    def showrectangle(self, id='1'):
        # function to send a command SHOWRECTANGLE
        data = id
        self.cdc_cmd("SHOWRECTANGLE " + data)
        return self.cdc_cmd("REDRAW")

    
    def undo(self):
        # function to send a command UNDO
        self.cdc_cmd("UNDO")
        return self.cdc_cmd("REDRAW")

    
    def _purgebuffer(self):
        # function to clear the receive buffer
        self.socket.setblocking(0)
        response = '.\r\n'
        while response != '':
            try:
                response = self.socket.recv(1024)
            except:
                response = ''
        self.socket.setblocking(1)
        return response


    def disconnect(self):

        # Close connexion to Skychart
        self.socket.close()