""" definition of app specific models
    moved into separate directory for the sake of maintainibility
"""
from .common_reading import readingClass


class Sliding_1min(readingClass):
    """ class: Sliding_1min
        defines database class for the e-meter data capturing records
    """
    class Meta:
        """ class: Meta
        """
        db_table = 'sliding_1min'
