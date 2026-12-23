class Trade:
      def __init__(self, pair, direction, entry, stop_loss, take_profit):
          self.pair = pair
          self.direction = direction
          self.entry = entry
          self.stop_loss = stop_loss
          self.take_profit = take_profit

      def validate_direction(self):
          if self.direction == "buy":
              if self.stop_loss >= self.entry:
                  return False

              if self.take_profit <= self.entry:
                  return False
              return True

          elif self.direction == "sell":
              if self.stop_loss <= self.entry:
                  return False
              if self.take_profit >= self.entry:
                  return True

              else:
                  return False

      def display_trade(self):
         print("pair: ", self.pair )    
         print("Direction:", self.direction)
         print("entry:", self.entry)
         print("stop_loss:", self.stop_loss)
         print("take_profit:", self.take_profit)


      def calculate_risk(self):
          risk = abs(self.entry - self.stop_loss)   
          return risk
    
      def calculate_reward(self):
          reward = abs(self.take_profit - self.entry)
          return reward
      
      def calculate_rr(self):
          risk= self.calculate_risk()
          reward = self.calculate_reward()
          return reward/risk