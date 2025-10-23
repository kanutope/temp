from logging import INFO, DEBUG

MODE = "PRD"
LOGGING = DEBUG

HOSTS = {
    'youless': '172.16.1.13',
}

API = {
    'identification': 'd?f=j',
    'primary': 'e?f=j',
    'secondary': 'f?f=j',
    'actual': 'a?f=j',
    'dayLog': 'V?f=j&m=',
    'hourLog': 'V?f=j&d=',
    '10-minuteLog': 'V?f=j&w=',
    'minuteLog': 'V?f=j&h=',
}

BASE = 'http://' + HOSTS["youless"]
API_URL = BASE +'/' + API["primary"]

LAPSE = 400   # 5 min + 100 sec

DELAYS = {
    "per3sec": 0.5,
    "Sliding_1min": 1.0,
    "Sliding_5min": 1.0,
    "Sliding_15min": 1.0,
}


FUNCTIONS = {
    "per3sec": {
        "sample": 3,
        "prio": 0,
        "delay": DELAYS["per3sec"],
        "target": "emeterReading",
    },
    "Sliding_1min": {
        "sample": 15,
        "period": 60,
        "prio": 1,
        "delay": DELAYS["Sliding_1min"],
        "target": "Sliding_1min",
    },
    "Sliding_5min": {
        "sample": 60,
        "period": 300,
        "prio": 2,
        "delay": DELAYS["Sliding_5min"],
        "target": "Sliding_5min",
    },
    "Sliding_15min": {
        "sample": 180,
        "period": 900,
        "prio": 3,
        "delay": DELAYS["Sliding_15min"],
        "target": "Sliding_15min",
    },
}
