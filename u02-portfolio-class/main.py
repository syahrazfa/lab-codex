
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

        stock_stocks = {stock: stock.returns() for stock in self.weights}
        periods = len(next(iter(stock_stocks.values())))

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

    def max_drawdown(self):
        returns = self.weighted_returns()

        # CWI
        cwi = [1.0]

        for r in returns:
            cwi.append(cwi[-1]*(1 + r))

        peak = cwi[0]
        max_dd = 0
        for value in cwi:
            peak = max(peak, value)
            drawdown = (peak - value) / peak  # positive number
            max_dd = max(max_dd, drawdown)  # now this works
        return max_dd  # returns e.g. -0.0092

if __name__ == '__main__':
    aapl = Stock("AAPL", [100, 110, 90, 95, 105])
    amzn = Stock("AMZN", [200, 210, 170, 180, 195])

    portfolio = Portfolio({
        aapl: 20000,
        amzn: 40000
    })

    print([round(r, 4) for r in portfolio.weighted_returns()])
    print(portfolio.correlation(aapl, amzn))
    print(portfolio.max_drawdown())