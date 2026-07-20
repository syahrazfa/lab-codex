class Stock:
    def __init__(self, ticker, prices):
        self.ticker = ticker
        self.prices = prices

    def returns(self):
        return [(self.prices[i] - self.prices[i-1]) / self.prices[i-1]
                for i in range(1, len(self.prices))]



    def volatility(self):
        returns = self.returns()
        n = len(returns)

        if n < 2:
            raise ValueError("Need at least two return values")

        # Mean
        mean = sum(returns) / n

        # Variance
        sum_squared_diff = 0
        for r in returns:
            sum_squared_diff += (r - mean) ** 2

        variance = sum_squared_diff / n

        # Standard Deviation
        std = variance ** 0.5

        return std

    # property
    @property
    def latest_price(self):
        return self.prices[-1]

if __name__ == "__main__":
    s = Stock("AAPL", [100, 200, 205, 198, 192])
    print(s.latest_price)
    print(s.volatility())
    print(s.returns())