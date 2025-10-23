""" initial part that can be loaded into an interactive python scripting session
"""
import os

# set up the Django environment
from django import setup


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'domus.settings')
setup()  # permits importing the module straight from 'python3'

# import *MUST* be performed after Django environment set-up
from candc.my_models.latest_data import latestData
from candc.handler import handlerClass

# ec = emeterCapture()

models = ["emeterReading", "Sliding_1min", "Sliding_5min", "Sliding_15min"]
for mdl in models:
    hndl = handlerClass(mdl)
    print(vars(hndl.get_latest()))

for mdl in models:
    qset = latestData.objects.filter(name=mdl).values('ts')
    print(qset.query)
    print(qset)