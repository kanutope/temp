""" definition of app specific models
    moved into separate directory for the sake of maintainibility
"""
from json import loads as JSONloads

from django.db import models
from django.core import serializers

from commons.epoch2str import epoch2str

from .latest_data import latestData


JSONSerializer = serializers.get_serializer("json")


# t = [{
#     "ts":1745916206,
#     "net": 6590.701,
#     "pwr": 5,
#       . . .
#     }]
#
class readingClass(models.Model):
    """ class: readingClass
        super class providing the common features for the different database classes
        implementing the e-meter data capturing records
    """
    ts = models.BigIntegerField('time stamp',  primary_key=True, default=models.functions.Now()) # "tm":1760438117
    net = models.DecimalField('net total', max_digits=10, decimal_places=3)     # "net": 5987.433
    pwr = models.IntegerField('power')                                          # "pwr": 569
    wh = models.DecimalField('wh', max_digits=10, decimal_places=6, default=0)
    cnt = models.IntegerField("cnt", default=0)
    """ https://stackoverflow.com/a/48840770 """
    objects = models.Manager()
    # static
    serializer = JSONSerializer()

    class Meta:
        """ class: Meta
        """
        abstract = True

    def update_latest(self):
        """_summary_
        """
        rec = latestData.get_latest(self.__class__.__name__)
        if "ERROR" in rec or rec["ts"] < self.ts:
            serial = JSONloads(readingClass.serializer.serialize([self]))[0]    # returns singleton of one dict
            rec = latestData(name=self.__class__.__name__, ts=self.ts, fields=serial["fields"])
            rec.save()

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.update_latest()


    def __str__(self):
        """ string converted
        """
        return f"{epoch2str(self.ts)} net: {self.net} pwr: {self.pwr} wh: {self.wh}"
