""" definition of app specific models
    moved into separate directory for the sake of maintainibility
"""
from django.db import models
from django.core.exceptions import ObjectDoesNotExist

from commons.epoch2str import epoch2str


def not_initialized():
    return {'ERROR': 'not initialized'}

class latestData(models.Model):
    """ class: latestData
        defines database class for the 'latest records' - the most recent onces
    """
    name = models.CharField(max_length=132, primary_key=True)
    ts = models.DecimalField('time stamp',  max_digits=12, decimal_places=2, default=models.functions.Now())
    sample = models.IntegerField('sample period', default=0)
    period = models.IntegerField('duration period', default=0)
    count = models.IntegerField('sample count', default=0)
    fields = models.JSONField('latest record', default=not_initialized)
    """ https://stackoverflow.com/a/48840770 """
    objects = models.Manager()

    class Meta:
        """ class: Meta
        """
        db_table = 'latest_data'

    @classmethod
    def get_latest(cls, tbl):
        """ returns the latest (most recent) record
        """
        try:
            _rec = cls.objects.get(name=tbl)
            return {'name': _rec.name, 'ts': _rec.ts, 'fields': _rec.fields}
        except ObjectDoesNotExist:
            return {'ERROR': f"'{tbl}' - no latest record found"}

    def __str__(self):
        """ string converted
        """
        return f"{epoch2str(self.ts)} - object: {self.name}, ts: {self.ts}, fields: {self.fields}"
