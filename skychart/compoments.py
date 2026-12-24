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
    
    
    def getobs(self):
        # function to send a command GETOBS
        return self.cdc_cmd("GETOBS")

    def getdec(self):
        # function to send a command GETDEC
        return self.cdc_cmd("GETDEC")

    
    def getra(self):
        # function to send a command GETRA
        return self.cdc_cmd("GETRA")

    
    def getriseset(self):
        # function to send a command GETRISESET
        return self.cdc_cmd("GETRISESET")

    
    def getselectedobject(self):
        # function to send a command GETSELECTEDOBJECT
        return self.cdc_cmd("GETSELECTEDOBJECT")

    
    def isavalable(self):
        # Find Failed! in data and return False if exist
        if "Failed!" in self.data:
            return False
        else:
            return True

    
    def _purgebuffer(self):
        # function to clear the receive buffer
        self.socket.setblocking(0)
        response = '.\r\n'
        while response != '':
            try:
                response = self.socket.recv(1024)
                response = self.socket.recv(1024)
                response = self.socket.recv(1024)
            except:
                response = ''
        self.socket.setblocking(1)
        return response


    def disconnect(self):

        # Close connexion to Skychart
        self.socket.close()