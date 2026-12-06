"""Simple long/cash backtest; signals must be known at each starting close."""
import math

def backtest(closes, signals, cost_bps=0.0):
    if len(closes) != len(signals) or len(closes) < 2:
        raise ValueError("Need matching price and signal series")
    if any(not math.isfinite(p) or p <= 0 for p in closes):
        raise ValueError("Prices must be positive and finite")
    if any(s not in (0, 1) for s in signals) or not 0 <= cost_bps < 10000:
        raise ValueError("Invalid signals or costs")
    returns = []
    previous = 0
    for i in range(len(closes)-1):
        position = signals[i]
        cost = abs(position - previous) * cost_bps / 10000
        gross = position * (closes[i+1] / closes[i] - 1)
        returns.append((1-cost)*(1+gross)-1)
        previous = position
    return returns
