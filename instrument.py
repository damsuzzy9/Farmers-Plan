INSTRUMENTS = {

    "EURUSD": {
        "type": "forex",
        "pip_size": 0.0001
    },

    "GBPUSD": {
        "type":"forex",
        "pip_size": 0.0001
    },

    "EURJPY":{
        "type":'forex',
        "pip_size": 0.0001
    },

    "XAUUSD":{
        "type" : "gold",
        "tick_size": 0.01
    },

    "BTCUSD": {
        "type":"crypto",
        "tick_size": 0.01
    },

    "BTCUSDT":{
         "type": "crypto",
         "tick_size": 0.01
    },

    "NAS100":{
        "type":"index",
        "tick_size": 0.01
    },

    "SP500":{
        "type":"index",
        "tick_size": 0.01
    }

}

def get_instrument(pair):
    pair = pair.upper()

    if pair  not in INSTRUMENTS:
        print("instrument not found")
        return None

    return INSTRUMENTS[pair]