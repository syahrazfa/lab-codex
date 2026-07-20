
class Stock:
    def __init__(self, ticker, prices):
        self.ticker = ticker
        self.prices = prices

    def returns(self):
        return [(self.prices[i] - self.prices[i-1]) / self.prices[i-1]
                for i in range(1, len(self.prices))]



    def std(self):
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

        variance = sum_squared_diff / (n-1)

        # Standard Deviation
        std = variance ** 0.5

        return std

class Portfolio:
    def __init__(self, holdings):
        self.holdings = holdings
        self.total = sum(holdings.values())

        total = sum(holdings.values())

        self.weights = {
            stock: amount / total
            for stock, amount in holdings.items()
        }

    def weighted_returns(self):

        first_stocks = next(iter(self.holdings))
        periods = len(first_stocks.returns())

        portfolio_returns = []

        for i in range(periods):

            total_return = 0

            for stock,weight in self.weights.items():
                total_return += stock.returns()[i] * weight

            portfolio_returns.append(total_return)

        return portfolio_returns

    def covariance(self, x, y):
        # Note that it must have the same length
        if len(x) != len(y):
            raise ValueError("x and y must have the same length")

        n = len(x)

        if n < 2:
            raise ValueError("Need at least two return values")

        mean_x = sum(x) / n
        mean_y = sum(y) / n

        cov = 0
        for i in range(n):
            cov += (x[i] - mean_x) * (y[i] - mean_y)

        return cov / (n-1)

    def correlation(self, stock1, stock2):
        x = stock1.returns()
        y = stock2.returns()

        cov = self.covariance(x, y)

        return cov / (stock1.std() * stock2.std())

if __name__ == '__main__':
    aapl = Stock("AAPL", [100, 102, 101, 104, 105])
    amzn = Stock("AMZN", [200, 198, 202, 205, 210])

    portfolio = Portfolio({
        aapl: 20000,
        amzn: 40000
    })

    print(portfolio.weighted_returns())
    print(portfolio.correlation(aapl, amzn))