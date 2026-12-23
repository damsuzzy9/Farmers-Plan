import MetaTrader5 as mt5


def connect_mt5():
    # Initialize the MetaTrader 5 connection
    if not mt5.initialize():
        print("MT5 initialization failed")
        print("Error:", mt5.last_error())
        return False
    print("MT5 connected successfully")
    return True
    

def get_symbol_info(symbol):
    # Get symbol information
    if not mt5.symbol_select(symbol, True):
        print(f"could not select symbol {symbol}")
        return None
    
    info = mt5.symbol_info(symbol)    

    if info is None:
        print(f"Could not get information for{symbol}")
        return None
    
    return info

def disconnect_mt5():
    mt5.shutdown()



     