"""Performance metrics for periodic decimal returns and closed-trade P&L."""
import math
import statistics

def max_drawdown(returns):
    equity = peak = 1.0
    worst = 0.0
    for value in returns:
        if not math.isfinite(value) or value < -1:
            raise ValueError("Invalid return")
        equity *= 1 + value
        peak = max(peak, equity)
        worst = max(worst, 1 - equity / peak)
    return worst

def sharpe_ratio(returns, periods_per_year=252, risk_free_per_period=0.0):
    values = [r - risk_free_per_period for r in returns]
    if periods_per_year <= 0 or len(values) < 2 or not all(map(math.isfinite, values)):
        raise ValueError("Invalid inputs")
    sd = statistics.stdev(values)
    return statistics.mean(values) / sd * math.sqrt(periods_per_year) if sd else None

def profit_factor(trade_pnl):
    values = list(trade_pnl)
    if not all(map(math.isfinite, values)):
        raise ValueError("Invalid P&L")
    gains = sum(v for v in values if v > 0)
    losses = -sum(v for v in values if v < 0)
    return gains / losses if losses else (math.inf if gains else None)
