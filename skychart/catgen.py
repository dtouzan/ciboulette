"""
class create line HDR CatGen catalog
"""

__authors__ = ("Dominique Touzan","ciboulette module")
__contact__ = ("dtouzan@gmail.com","https://github.com/dtouzan/ciboulette")
__copyright__ = "MIT"
__date__ = "2026-12-21"
__version__= "1.0.0"

class createline:
    """
    For create line to HDR file
    """
    
    def __init__(self):
        self.title = ""
        self.positions = "00h00m00s +00d00m00s"
        self.magnitude = "1.00"
        self.size = "200.00"
        self.instrument = ""
        self.collection = ""
        self.abstract = ""
        self.line = ""

    def data(self):
        """
        Create line for HDR file
        """
        title = self.title.ljust(20, ' ')
        positions = self.positions.ljust(23, ' ')
        magnitude = self.magnitude.ljust(7, ' ')
        size = self.size.ljust(10, ' ')
        instrument = self.instrument.ljust(80, ' ')
        collection = self.collection.ljust(60, ' ')
        abstract = self.abstract.ljust(254, ' ')       
        self.line = title + positions + magnitude + size + instrument + collection + abstract
        return self.line
