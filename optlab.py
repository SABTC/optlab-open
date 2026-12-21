"""Educational, linear cash-settled option analytics. No exchange integration."""
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Leg:
    kind: str
    strike: float
    quantity: float
    premium: float
    def __post_init__(self):
        if self.kind not in ("call", "put") or not all(map(math.isfinite, (self.strike,self.quantity,self.premium))) or self.strike <= 0 or self.premium < 0:
            raise ValueError("Invalid option leg")
    def pnl(self, spot):
        if not math.isfinite(spot) or spot < 0:
            raise ValueError("Invalid spot")
        intrinsic = max(spot-self.strike,0) if self.kind == "call" else max(self.strike-spot,0)
        return self.quantity*(intrinsic-self.premium)

def scenario_grid(legs, spots):
    """Expiration P&L, same expiry only; excludes fees and margin."""
    legs = tuple(legs)
    return [(s, sum(leg.pnl(s) for leg in legs)) for s in spots]

def realized_volatility(prices, periods_per_year):
    """Annualized sample standard deviation of log returns."""
    prices = tuple(prices)
    if len(prices)<3 or not math.isfinite(periods_per_year) or periods_per_year<=0 or any(not math.isfinite(p) or p<=0 for p in prices):
        raise ValueError("Invalid price series or annualization factor")
    import statistics
    returns = [math.log(b)-math.log(a) for a,b in zip(prices,prices[1:])]
    return statistics.stdev(returns)*math.sqrt(periods_per_year)
