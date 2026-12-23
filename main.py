from risk_calculator import (
    calculate_risk, 
      calculate_stop_distance,
      calculate_risk_per_lot,
      calculate_position_size
)
from instrument import get_instrument
from rr_calculator import risk_reward
from journal import save_trade
from trade import Trade

# =======================
# ACCOUNT INFORMATION
# ######################

try: 
   balance = float(input('Account Balance:'))
   risk_percent = float(input('Risk %:'))

except ValueError:
  print("Please enter a valid numbers") 
  exit()

# ACCOUNT VALIDATION

if balance <= 0 :

    print("Account balance must be greater than 0. ")
    exit()

if risk_percent <= 0:
    print("Risk percentage must be greater than 0.")
    exit()

# ================================
# TRADING PAIR 
# =============================


pair = input("Trading pair(e.g. EURUSD):").strip().upper()

instrument = get_instrument(pair)

if instrument is None:
    print("invalid trading pair.")
    exit()

print("instrument:", instrument)

# =============================
# TRADE DIRECTION
# ============================

direction = input("Trade Direction (buy/sell):").strip().lower()

if direction not in ["buy", "sell"]:
    print("Trade direction must buy or sell.")
    exit()

# ============================
# PRICE INPUTS
# ===========================

try:
    entry = float(input("Entry Price:"))
    take_profit = float(input("Take Profit:"))
    stop_loss = float(input("Stop Loss:"))

except ValueError:
    print("Please entry valid numbers.")
    exit()

if entry <= 0 or stop_loss <=0 or take_profit <= 0:

    print("Entry price must be greater than 0.")
    exit()




# ===========================
# BUY AND SELL VALIDATION
# =============================

if direction == "buy":

    if stop_loss >= entry:       
        print(" For a BUY , Stop Loss must be below Entry.")
        exit()
    if take_profit <= entry:
       print("For a BUY, Take Profit must be above Entry.")
       exit()
elif direction == "sell":

    if stop_loss <= entry:
        print("For a SELL, Stop Loss must be above Entry.")
        exit()
    if take_profit >= entry:
       
       print("For a SELL, Take Profit must be below Entry.")
       exit()

    if take_profit <= 0:       

       print("Take profit must be greater than 0.")
       exit()


# CALCULATE ACCOUNT RISK
risk_amount = calculate_risk(balance, risk_percent)

if risk_amount is None:
    print("Unable to calculate risk.")
    exit()

# CALCULATE STOP DISTANCE
stop_distance = calculate_stop_distance( 
    pair, 
    entry, 
    stop_loss
    )

if stop_loss is None or stop_distance <= 0:
    print("Unable to calculate stop distance.")


# GET INSTRUMNET AND CVOLUME SPECIFICATIONS
print()
print("Enter verified specification for", pair)

try:
     value_per_increment = float(input("Money value per pip/tick for 1 lot  (account currency):"))
     volume_min = float(input("minimum volume:"))
     volume_max = float(input("maximum volume:"))
     volume_step = float(input("volume step:"))

except ValueError:
     print("Please enter valid numbers.")

if (
    value_per_increment <=0
    or volume_min <=0
    or volume_max <= volume_min
    or volume_step <= 0
):
    print("Invalid instrument specification.")
    exit()

# CALCULATE RISK PER LOT
risk_per_lot = calculate_risk_per_lot( 
    stop_distance,
    value_per_increment
)    
if risk_per_lot is None or risk_per_lot <=0:
    print("Unable to calculate risk per lot.")
    exit()


# CALCULATE POSITION SIZE
position = calculate_position_size(
    risk_amount,
    risk_per_lot,
    volume_min,
    volume_max,
    volume_step
)    

if position is None:
    print("No permitted volume fits within your risk budget.")
    print("The minimum volume may exceed your allowed risk.")
    exit()

# CALCULATE RISK-REWARD RATIO
rr = risk_reward(entry, stop_loss, take_profit)

if rr is None or rr <=0:
    print(" Unable to calculate risk-reward ratio")
    exit()

 # CREATE TRADE OBJECT
trade1 = Trade(
     pair,
     direction,
     entry,
     stop_loss,
     take_profit
 )   

# DISPLAY TRADE DETAILS
print()
print("======== TRADE DETAILS ========")
trade1.display_trade()

# DISPLAY CALCULATION

print()
print("====== RISK ANALYSIS ======")
print(f"Account Balance:{balance:.2f}")
print(f"RISK Percentage:{risk_percent:.2f}%")
print(f"Money at Risk:{risk_amount:.2f}")
print(f"Stop Distance:{stop_distance:.2f}increments")
print(f"Risk per Lot:{risk_per_lot:.2f}")
print(f"Risk-Reward:1:{rr:.2f}")
print(f"Position Size: {position:.8f}lots")

# SAVE TRADE TO JOURNAL
save_trade(trade1)

print()
print("Trade saved successfully")