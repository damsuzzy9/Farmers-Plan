from mt5_connector import connect_mt5, get_symbol_info, disconnect_mt5
from risk_calculator import calculate_mt5_position_size

if connect_mt5():
    symbol = "EURUSD"

    info = get_symbol_info(symbol)
    if info:
        
        print("Symbol:", info.name)
        print("Tick Size:",info.trade_tick_size)
        print("Contract Size:",info.trade_contract_size)
        print("Minimum Volume:", info.volume_min)
        print("Maximum Volume:", info.volume_max)
        print("Volume Step:", info.volume_step)

        account_risk = 100

        entry = 1.17000
        stop_loss = 1.16500

        position_size = calculate_mt5_position_size(
            account_risk,
            entry,
            stop_loss,
            info
        )

        print("Position Size:", position_size)

disconnect_mt5()