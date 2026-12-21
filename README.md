# OPTLAB Open

An independent, dependency-free Python toolkit for educational quantitative research on linear options and realized volatility.

## Features
- Signed option legs and same-expiry expiration P&L.
- Spot scenario grids for portfolio stress exploration.
- Annualized sample volatility of log returns.
- Input validation and automated unit tests.

## Example
```python
from optlab import Leg, scenario_grid
legs = [Leg('call', 100, 1, 5), Leg('put', 100, 1, 5)]
print(scenario_grid(legs, [80, 100, 120]))
# [(80, 10), (100, -10), (120, 10)]
```

Run tests with `python -m unittest -v` using Python 3.10 or newer.

## Scope and limitations
This early-stage toolkit assumes linear cash settlement, premiums in quote currency per underlying unit, signed quantities and a common expiry. It does not model pre-expiry valuation, transaction costs, margin, liquidity or execution. Volatility annualization requires regularly spaced observations and a user-supplied periods-per-year factor. No trading recommendations or exchange connectivity are provided.

## Contributing
Reproducible bug reports, mathematical corrections, tests and documentation improvements are welcome. Include assumptions and a minimal example.

## Roadmap
Data adapters, additional risk metrics and more extensive validation are planned, not implemented.
