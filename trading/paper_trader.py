class PaperTrader:
    def __init__(self, initial_cash=100000):
        self.cash = initial_cash
        self.position = 0

    def execute_trade(self, decision, price):
        if decision == "BUY" and self.cash >= price:
            self.position += 1
            self.cash -= price
            print(f"🟢 BUY executed at {price}")

        elif decision == "SELL" and self.position > 0:
            self.position -= 1
            self.cash += price
            print(f"🔴 SELL executed at {price}")

        else:
            print("🟡 HOLD — no trade executed")

    def portfolio_value(self, price):
        return self.cash + self.position * price