""" definition of app specific models
    moved into separate directory for the sake of maintainibility
"""
from django.db import models

from .common_reading import readingClass


class emeterReading(readingClass):
    """ class: emeterReading
        defines database class for the e-meter data capturing records
    """
    class Meta:
        """ class: Meta
        """
        db_table = 'emeter_reading'

    # http://172.16.1.13/e?f=j
    # [{"tm":1760438117,"net": 5987.433,"pwr": 569,"ts0":1754047800,"cs0": 0.000,"ps0": 0,
    #   "p1": 4923.365,"p2": 6347.487,"n1": 3750.355,"n2": 1533.064,"gas": 0.000,"gts":0}]
    # [https://www.youless.nl/downloads.html?file=files/downloads/youless-ls120-handleiding-1.52.pdf]
    # tm  : Unix time UTC hoofdmeter uitlezing
    # net : Netto totaal hoofdmeter meterstand in kWh
    # pwr : Netto vermogen hoofdmeter in watt
    # ts0 : Unix time UTC tijdstempel S0 input uitlezing
    # cs0 : S0 tellerstand in kWh
    # ps0 : S0 vermogen in watt
    # p1  : P1 import meterstand tarief 1 in kWh
    # p2  : P1 import meterstand tarief 2 in kWh
    # n1  : P1 export meterstand tarief 1 in kWh
    # n2  : P1 export meterstand tarief 2 in kWh
    # gas : P1 MBUS gas meterstand in m3
    # gts : P1 MBUS gas lokale tijdstempel yymmddhhmm

    tm = models.BigIntegerField('sample time', default=0)                                  # "tm":1760438117
    p1 = models.DecimalField('import 1', max_digits=10, decimal_places=3, default=0)       # "p1": 4923.365
    p2 = models.DecimalField('import 2', max_digits=10, decimal_places=3, default=0)       # "p2": 6347.487
    n1 = models.DecimalField('export 1', max_digits=10, decimal_places=3, default=0)       # "n1": 3750.355
    n2 = models.DecimalField('export 2', max_digits=10, decimal_places=3, default=0)       # "n2": 1533.064
