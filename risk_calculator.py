
from decimal import Decimal, ROUND_FLOOR

from instrument import INSTRUMENTS, get_instrument

# ===============================
# ACCOUNT RISK
# =============================

def calculate_risk(balance, risk_percent):
    
    if balance <= 0 or risk_percent <=0:
        return None
    
    return balance * (risk_percent / 100)

# ===========================
# STOP LOSS DISTANCE
# ==============================

def calculate_stop_distance(pair, entry, stop_loss):

    instrument = get_instrument(pair)

    if instrument is None:
        return None
    
    price_distance = abs(entry - stop_loss)

    if price_distance <=0:
        return None

    # Forex instrument use pip_size.
    # Other instrument use tick_size.
    
    if instrument["type"] == "forex":
        increment = instrument.get("pip_size")
    else:
        increment = instrument.get("tick_size")

    if increment is None or increment <= 0:
        return None

    return price_distance / increment        

    
# =============================
# RISK PER LOT
#==============================

def calculate_risk_per_lot(stop_distance, value_per_increment ):
    "Calculate the money risk for one lot."


    if stop_distance is None or stop_distance <=0:
        return None

    if value_per_increment is None or value_per_increment <=0:
        return None

    return stop_distance * value_per_increment

# =========================
# POSITION SIZE
# =======================

def calculate_position_size(
    account_risk,
    risk_per_lot,
    volume_min,
    volume_max, 
    volume_step
):

    if account_risk is None or account_risk <=0:
        return None

    if risk_per_lot is None or risk_per_lot <= 0:
        return None

    if volume_min <= 0 or volume_max < volume_min:
        return None

    if volume_step <= 0:
        return None

# Convert numbers to Decimal for reliable decimal arithmetic.

    account_risk = Decimal(str(account_risk))
    risk_per_lot = Decimal(str(risk_per_lot))
    minimum = Decimal(str(volume_min))
    maximum = Decimal(str(volume_max))
    step = Decimal(str(volume_step))


 # Calculate the maximum volume allowed by the risk budget.
    raw_volume = account_risk / risk_per_lot

 # Stop if the minimum volume exceed the risk budget.
    if raw_volume < minimum:
        
     return None

 # Do not exceed the maximum permitted volume.
    allowed_volume = min(raw_volume, maximum)

 # Round Down to a permitted volume increment

    steps = ((allowed_volume - minimum ) / step).to_integral_value(rounding = ROUND_FLOOR)
 
    position_size = minimum + (step * steps)

    return float(position_size)
    



    


def calculate_mt5_position_size(account_risk, entry, stop_loss, symbol_info):

    if account_risk is None or account_risk <= 0:
        return None
    
    if symbol_info is None:
        return None

    price_distance = abs(entry - stop_loss)

    if price_distance <= 0:
        return None

    tick_size = symbol_info.trade_tick_size
    tick_value = symbol_info.trade_tick_value

    if tick_size <= 0 or tick_value <= 0:
        return None

    ticks_distance = price_distance / tick_size

    risk_per_lot = ticks_distance * tick_value

    if risk_per_lot <= 0:
        return None

    position_size = account_risk / risk_per_lot

    position_size = min (
        position_size,
        symbol_info.volume_max
    )

    if position_size < symbol_info.volume_min:
        return None

    position_size = (
        int(
            (position_size - symbol_info.volume_min)/ symbol_info.volume_step
            
            )
            * symbol_info.volumme_step
            + symbol_info.volume_min
     )

    return position_size