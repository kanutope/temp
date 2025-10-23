""" definition of app specific models
    moved into separate directory for the sake of maintainibility
"""
from .common_reading import readingClass


class Sliding_5min(readingClass):
    """ class: Sliding_5min
        defines database class for the e-meter data capturing records
    """
    class Meta:
        """ class: Meta
        """
        db_table = 'sliding_5min'
