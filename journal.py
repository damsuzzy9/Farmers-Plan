import csv 

def save_trade(trade):
 with open("trades.csv", "a" , newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
      trade.pair,
      trade.direction,
      trade.entry,
      trade.stop_loss,
      trade.take_profit
    ])
