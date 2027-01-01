"""
class components skychart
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

class component:
    """
    Component base for skychart server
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
        response = '.\r\n'
        response = self.socket.recv(1024)
        self.data = str(response.decode('utf-8'))  
        if "Failed!" in str(response):
            return False
        else:
            return True


    def abrtslew(self):
        # function to send a command ABORTSLEW
        self.cdc_cmd("ABORTSLEW")
        return self.cdc_cmd("REDRAW")


    def abrtslewindi(self):
        # function to send a command ABORTSLEWINDI
        self.cdc_cmd("ABORTSLEWINDI")
        return self.cdc_cmd("REDRAW")
            
    
    def allsky(self):
        # function to send a command ALLSKY
        self.cdc_cmd("ALLSKY")
        return self.cdc_cmd("REDRAW")


    def centercursor(self):
        # function to send a command CENTRECURSOR
        self.cdc_cmd("CENTRECURSOR")
        return self.cdc_cmd("REDRAW")
        
    
    def cleanupmap(self):
        # function to send a command CLEANUPMAP
        return self.cdc_cmd("CLEANUPMAP")


    def closechart(self, chartname='Dataset'):
        # function to send a command CLOSECHART window
        # default 'Dataset'
        # /!\ No check       
        data = chartname
        self.cdc_cmd("CLOSECHART " + data)
        return self.cdc_cmd("REDRAW")


    def connectindi(self):
        # function to send a command CONNECTINDI
        self.cdc_cmd("CONNECTINDI")
        return self.cdc_cmd("REDRAW")


    def connecttelescope(self):
        # function to send a command CONNECTTELESCOPE
        self.cdc_cmd("CONNECTTELESCOPE")
        return self.cdc_cmd("REDRAW")

    
    def disconnectindi(self):
        # function to send a command DISCONNECTINDI
        self.cdc_cmd("DISCONNECTINDI")
        return self.cdc_cmd("REDRAW")


    def disconnecttelescope(self):
        # function to send a command DISCONNECTTELESCOPE
        self.cdc_cmd("DISCONNECTTELESCOPE")
        return self.cdc_cmd("REDRAW")
        
        
    def flipx(self):
        # function to send a command FLIPX
        self.cdc_cmd("FLIPX")
        return self.cdc_cmd("REDRAW")

    
    def flipy(self):
        # function to send a command FLIPX
        self.cdc_cmd("FLIPY")
        return self.cdc_cmd("REDRAW")

    
    def getautosky(self):
        # function to send a command GETAUTOSKY
        return self.cdc_cmd("GETAUTOSKY")

    
    def getchartaqeqsys(self):
        # function to send a command GETCHARTEQSYS
        return self.cdc_cmd("GETCHARTEQSYS")
            

    def getcursor(self):
        # function to send a command GETCURSOR
        return self.cdc_cmd("GETCURSOR")


    def getcoordbox(self):
        # function to send a command GETCOORBOX
        return self.cdc_cmd("GETCOORBOX")

    
    def getdate(self):
        # function to send a command GETDATE
        return self.cdc_cmd("GETDATE")

    
    def getdec(self):
        # function to send a command GETDEC
        return self.cdc_cmd("GETDEC")


    def geteqgrid(self):
        # function to send a command GETEQGRID
        return self.cdc_cmd("GETEQGRID")


    def getfov(self):
        # function to send a command GETFOV
        return self.cdc_cmd("GETFOV")
    

    def getgrid(self):
        # function to send a command GETGRID
        return self.cdc_cmd("GETGRID")


    def getinfobox(self):
        # function to send a command GETINFOBOX
        return self.cdc_cmd("GETINFOBOX")

    
    def getmsgbox(self):
        # function to send a command GETMSGBOX
        return self.cdc_cmd("GETMSGBOX")

    
    def getnebmode(self):
        # function to send a command GETNEBMODE
        return self.cdc_cmd("GETNEBMODE")

        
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


    def getscoperates(self):
        # function to send a command GETSCOPERATES
        return self.cdc_cmd("GETSCOPERATES")


    def getscoperadec(self):
        # function to send a command GETSCOPERADEC
        return self.cdc_cmd("GETSCOPERADEC")


    def getselectedobject(self):
        # function to send a command GETSELECTEDOBJECT
        return self.cdc_cmd("GETSELECTEDOBJECT")


    def getstarmode(self):
        # function to send a command GETSTARMODE
        return self.cdc_cmd("GETSTARMODE")

    
    def gettz(self):
        # function to send a command GETTZ
        return self.cdc_cmd("GETTZ")


    def help(self):
        # function to send a command ?
        return self.cdc_cmd("?")

    
    def idcenter(self):
        # function to send a command IDCENTER
        return self.cdc_cmd("IDCENTER")


    def idcursor(self):
        # function to send a command IDCURSOR
        return self.cdc_cmd("IDCURSOR")


    def idscope(self):
        # function to send a command IDSCOPE
        return self.cdc_cmd("IDSCOPE")

    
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

    
    def movescope(self, values='00.00 00.00'):
        # function to send a command MOVESCOPE RA Dec
        # default '00.00 00.00'
        # /!\ No check      
        data = values
        self.cdc_cmd("MOVESCOPE " + data)
        return self.cdc_cmd("REDRAW")


    def markcenteroff(self):
        # function to send a command MARKCENTER OFF
        self.cdc_cmd("MARKCENTER OFF")
        return self.cdc_cmd("REDRAW")

    def moveeast(self):
        # function to send a command MOVEEAST
        self.cdc_cmd("MOVEEAST")
        return self.cdc_cmd("REDRAW")    
        
        
    def movewest(self):
        # function to send a command MOVEWEST
        self.cdc_cmd("MOVEWEST")
        return self.cdc_cmd("REDRAW")    
        
        
    def movenorth(self):
        # function to send a command MOVENORTH
        self.cdc_cmd("MOVENORTH")
        return self.cdc_cmd("REDRAW")    
        
        
    def movesouth(self):
        # function to send a command MOVESOUTH
        self.cdc_cmd("MOVESOUTH")
        return self.cdc_cmd("REDRAW")    

    
    def movenortheast(self):
        # function to send a command MOVENORTHEAST
        self.cdc_cmd("MOVENORTHEAST")
        return self.cdc_cmd("REDRAW")    
        
        
    def movenorthwest(self):
        # function to send a command MOVENORTHWEST
        self.cdc_cmd("MOVENORTHWEST")
        return self.cdc_cmd("REDRAW")    
        
        
    def movesoutheast(self):
        # function to send a command MOVESOUTHEAST
        self.cdc_cmd("MOVESOUTHEAST")
        return self.cdc_cmd("REDRAW")    
        
        
    def movesouthwest(self):
        # function to send a command MOVESOUTHWEST
        self.cdc_cmd("MOVESOUTHWEST")
        return self.cdc_cmd("REDRAW")    

    
    def newchart(self, chartname='Dataset'):
        # function to send a command NEWCHART window
        # default 'Dataset'
        # /!\ No check       
        data = chartname
        self.cdc_cmd("NEWCHART " + data)
        return self.cdc_cmd("REDRAW")

    
    def planisheredateon(self):
        # function to send a command PLANISPHEREDATE ON
        self.cdc_cmd("PLANISPHEREDATE ON")
        return self.cdc_cmd("REDRAW")


    def planisheredateoff(self):
        # function to send a command PLANISPHEREDATE OFF
        self.cdc_cmd("PLANISPHEREDATE OFF")
        return self.cdc_cmd("REDRAW")


    def planisheretimeon(self):
        # function to send a command PLANISPHERETIME ON
        self.cdc_cmd("PLANISPHERETIME ON")
        return self.cdc_cmd("REDRAW")


    def planisheretimeoff(self):
        # function to send a command PLANISPHERETIME OFF
        self.cdc_cmd("PLANISPHERETIME OFF")
        return self.cdc_cmd("REDRAW")

    
    def savepng(self):
        # function to send a command SAVEIMG PNG/JPEG/BMP Fichiername quality 
        # Default PNG USERPROFILE\CDCdate_time.png 100      
        values = "SAVEIMG PNG " + os.getenv("USERPROFILE") + "\\" + "CDC" + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + ".png" + " 100"
        return self.cdc_cmd(values)

    
    def redo(self):
        # function to send a command REDO
        self.cdc_cmd("REDO")
        return self.cdc_cmd("REDRAW")
    
        
    def resize(self, width=800, height=800):
        # function to send a command RESIZE
        size = str(width) + ' ' + str(height)
        self.cdc_cmd("RESIZE " + size)
        return self.cdc_cmd("REDRAW")

    
    def rotright(self):
        # function to send a command ROT+
        self.cdc_cmd("ROT+")
        return self.cdc_cmd("REDRAW")
    

    def rotleft(self):
        # function to send a command ROT-
        self.cdc_cmd("ROT-")
        return self.cdc_cmd("REDRAW")

    
    def scopemoveaxisra(self, speed='3'):
        # function to send a command SCOPEMOVEAXIS axe(0/1) vitesse(1..9)
        # default speed '3'
        # /!\ No check       
        data = speed
        self.cdc_cmd("SCOPEMOVEAXIS 0 " + data)
        return self.cdc_cmd("REDRAW")

    
    def scopemoveaxisdec(self, speed='3'):
        # function to send a command SCOPEMOVEAXIS axe(0/1) vitesse(1..9)
        # default speed '3'
        # /!\ No check       
        data = speed
        self.cdc_cmd("SCOPEMOVEAXIS 1 " + data)
        return self.cdc_cmd("REDRAW")
    
    
    def search(self, name="M76"):
        # function to send a command SEARCH
        return self.cdc_cmd("SEARCH " + name)


    def selectchart(self, chartname='Dataset'):
        # function to send a command SELECTCHART window
        # default 'Dataset'
        # /!\ No check       
        data = chartname
        self.cdc_cmd("SELECTCHART " + data)
        return self.cdc_cmd("REDRAW")

        
    def setautoskyon(self):
        # function to send a command SETAUTOSKY ON
        self.cdc_cmd("SETAUTOSKY ON")
        return self.cdc_cmd("REDRAW")


    def setautoskyoff(self):
        # function to send a command SETAUTOSKY OFF
        self.cdc_cmd("SETAUTOSKY OFF")
        return self.cdc_cmd("REDRAW")

    
    def setcircle(self, values='9 60.00 0.00 0.00'):
        # function to send a command SETCIRCLE number diameter angle offset
        # default '9 60.00 0.00 0.00'
        # /!\ No check
        data = values
        self.cdc_cmd("SETCIRCLE " + data)
        return self.cdc_cmd("REDRAW")

    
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

    
    def setcursor(self, values='pixelX pixelY'):
        # function to send a command SETCURSOR pixelX pixelY
        # /!\ No check
        data = values
        self.cdc_cmd("SETCURSOR " + data)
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


    def setnebmodeon(self):
        # function to send a command SETNEBMODE 1
        self.cdc_cmd("SETNEBMODE 1")
        return self.cdc_cmd("REDRAW")


    def setnebmodeoff(self):
        # function to send a command SETNEBMODE 0
        self.cdc_cmd("SETNEBMODE 0")
        return self.cdc_cmd("REDRAW")


    def setobs(self, values='LAT:+49d35m00sLON:-000d21m00sALT:100mOBS:France/Telescope'):
        # function to send a command SETOBS LAT:+00d00m00sLON:+000d00m00s ALT:000mOBS:name
        # default 'LAT:+49d35m00sLON:-000d21m00sALT:100mOBS:France/Telescope'
        # /!\ No check
        data = values
        self.cdc_cmd("SETOBS " + data)
        return self.cdc_cmd("REDRAW")  
    
    
    def setposition(self, ra='00h00m00s', dec='+00d00m00s'):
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


    def setrectangle(self, values='10 200.00 200.00 0.00 0.00'):
        # function to send a command SETRECTANGLE number width height angle offset
        # default '10 200.00 200.00 0.00 0.00'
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
        

    def setnorth(self):
        # function to send a command SETNORTH
        self.cdc_cmd("SETNORTH")
        return self.cdc_cmd("REDRAW")

        
    def setsouth(self):
        # function to send a command SETSOUTH
        self.cdc_cmd("SETSOUTH")
        return self.cdc_cmd("REDRAW")

        
    def seteast(self):
        # function to send a command SETEAST
        self.cdc_cmd("SETEAST")
        return self.cdc_cmd("REDRAW")

        
    def setwest(self):
        # function to send a command SETWEST
        self.cdc_cmd("SETWEST")
        return self.cdc_cmd("REDRAW")
        
    
    def setzenith(self):
        # function to send a command SETZENITH
        self.cdc_cmd("SETZENITH")
        return self.cdc_cmd("REDRAW")


    def setstarmodeligne(self):
        # function to send a command SETSTARMODE 0
        self.cdc_cmd("SETSTARMODE 0")
        return self.cdc_cmd("REDRAW")

    
    def setstarmodephotographic(self):
        # function to send a command SETSTARMODE 1
        self.cdc_cmd("SETSTARMODE 1")
        return self.cdc_cmd("REDRAW")

    
    def setstarmodeparametric(self):
        # function to send a command SETSTARMODE 2
        self.cdc_cmd("SETSTARMODE 2")
        return self.cdc_cmd("REDRAW")

    
    def showcircle(self, values='1'):
        # function to send a command CIRCLE number_list
        # default '1'
        # Example '1,5,8'        
        data = values
        self.cdc_cmd("SHOWCIRCLE " + data)
        return self.cdc_cmd("REDRAW")
    
    
    def showrectangle(self, id='1'):
        # function to send a command SHOWRECTANGLE number_list
        # default '1'
        # Example '1,5,8' 
        data = id
        self.cdc_cmd("SHOWRECTANGLE " + data)
        return self.cdc_cmd("REDRAW")


    def showonlymeridianon(self):
        # function to send a SHOWONLYMERIDIAN ON
        self.cdc_cmd("SHOWONLYMERIDIAN ON")
        return self.cdc_cmd("REDRAW")

        
    def showonlymeridianoff(self):
        # function to send a SHOWONLYMERIDIAN OFF
        self.cdc_cmd("SHOWONLYMERIDIAN OFF")
        return self.cdc_cmd("REDRAW")


    def showalwaysmeridianon(self):
        # function to send a SHOWALWAYSMERIDIAN ON
        self.cdc_cmd("SHOWALWAYSMERIDIAN ON")
        return self.cdc_cmd("REDRAW")

        
    def showalwaysmeridianoff(self):
        # function to send a SHOWALWAYSMERIDIAN OFF
        self.cdc_cmd("SHOWALWAYSMERIDIAN OFF")
        return self.cdc_cmd("REDRAW")

    
    def slew(self, values='00.000 +00.000'):
        # function to send a command SLEW RAhr Dec (decimal values)
        # default '00.000 +00.000'
        # /!\ No check
        data = values
        self.cdc_cmd("SLEW " + data)
        return self.cdc_cmd("REDRAW")

    
    def slewindi(self, values='00.000 +00.000'):
        # function to send a command SLEWINDI RAhr Dec (decimal values)
        # default '00.000 +00.000'
        # /!\ No check
        data = values
        self.cdc_cmd("SLEWINDI " + data)
        return self.cdc_cmd("REDRAW")


    def showpictureon(self):
        # function to send a SHOWPICTURE ON
        self.cdc_cmd("SHOWPICTURE ON")
        return self.cdc_cmd("REDRAW")


    def showpictureoff(self):
        # function to send a SHOWPICTURE OFF
        self.cdc_cmd("SHOWPICTURE OFF")
        return self.cdc_cmd("REDRAW")


    def showbgimageon(self):
        # function to send a SHOWBGIMAGE ON
        self.cdc_cmd("SHOWBGIMAGE ON")
        return self.cdc_cmd("REDRAW")


    def showbgimageoff(self):
        # function to send a SHOWBGIMAGE OFF
        self.cdc_cmd("SHOWBGIMAGE OFF")
        return self.cdc_cmd("REDRAW")


    def syncindi(self, values='00.000 +00.000'):
        # function to send a command SYNCINDI RAhr Dec (decimal values)
        # default '00.000 +00.000'
        # /!\ No check
        data = values
        self.cdc_cmd("SYNCINDI " + data)
        return self.cdc_cmd("REDRAW")


    def sync(self, values='00.000 +00.000'):
        # function to send a command SYNC RAhr Dec (decimal values)
        # default '00.000 +00.000'
        # /!\ No check
        data = values
        self.cdc_cmd("SYNC " + data)
        return self.cdc_cmd("REDRAW")

    
    def tracktelescopeon(self):
        # function to send a TRACKTELESCOPE ON
        self.cdc_cmd("TRACKTELESCOPE ON")
        return self.cdc_cmd("REDRAW")

        
    def tracktelescopeoff(self):
        # function to send a TRACKTELESCOPE OFF
        self.cdc_cmd("TRACKTELESCOPE OFF")
        return self.cdc_cmd("REDRAW")

        
    def undo(self):
        # function to send a command UNDO
        self.cdc_cmd("UNDO")
        return self.cdc_cmd("REDRAW")

    
    def zoomup(self):
        # function to send a command ZOOM+
        self.cdc_cmd("ZOOM+")
        return self.cdc_cmd("REDRAW")


    def zoomdown(self):
        # function to send a command ZOOM-
        self.cdc_cmd("ZOOM-")
        return self.cdc_cmd("REDRAW")

    
    def zoomupmove(self):
        # function to send a command ZOOM+MOVE
        self.cdc_cmd("CENTRECURSOR")
        self.cdc_cmd("ZOOM+MOVE")
        return self.cdc_cmd("REDRAW")


    def zoomdownmove(self):
        # function to send a command ZOOM-MOVE
        self.cdc_cmd("CENTRECURSOR")
        self.cdc_cmd("ZOOM-MOVE")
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