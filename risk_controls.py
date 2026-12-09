"""Historical tail-risk metrics, scenario stress and risk-budget sizing.

All prices and P&L are MYR per metric tonne. These controls are exploratory
portfolio decision aids, not regulatory capital or investment advice.
"""

import math
import statistics as stats


def historical_tail_metrics(pnl, confidence=0.95):
    """Return one-month historical VaR and ES using the empirical left tail."""
    values = [float(value) for value in pnl]
    if len(values) < 2 or not all(math.isfinite(value) for value in values):
        raise ValueError("Provide at least two finite P&L observations.")
    if not 0.5 < confidence < 1:
        raise ValueError("Confidence must be between 0.5 and 1.")
    tail_count = max(1, math.ceil((1 - confidence) * len(values)))
    tail = sorted(values)[:tail_count]
    return {
        "confidence": confidence,
        "observations": len(values),
        "tail_count": tail_count,
        "var": max(0.0, -tail[-1]),
        "expected_shortfall": max(0.0, -stats.mean(tail)),
    }


def stress_scenarios(rows, cost=0.0):
    """Apply transparent, deterministic shocks to a one-tonne long inventory."""
    if not rows:
        raise ValueError("At least one backtest row is required.")
    worst_spot = min(rows, key=lambda row: row["spot"])
    strongest_futures = max(rows, key=lambda row: row["futures"])
    scenarios = [
        {
            "name": "Worst observed month",
            "spot_shock": worst_spot["spot"],
            "futures_shock": worst_spot["futures"],
            "ratio": worst_spot["ratio"],
            "basis": "Observed paired move",
        },
        {
            "name": "2× spot decline, futures flat",
            "spot_shock": min(0.0, 2 * worst_spot["spot"]),
            "futures_shock": 0.0,
            "ratio": worst_spot["ratio"],
            "basis": "Independent historical spot shock",
        },
        {
            "name": "Spot flat, 2× futures rally",
            "spot_shock": 0.0,
            "futures_shock": max(0.0, 2 * strongest_futures["futures"]),
            "ratio": strongest_futures["ratio"],
            "basis": "Independent historical futures shock",
        },
    ]
    for scenario in scenarios:
        scenario["pnl"] = scenario["spot_shock"] - scenario["ratio"] * (
            scenario["futures_shock"] + cost
        )
        scenario["loss"] = max(0.0, -scenario["pnl"])
    return scenarios


def risk_budget_capacity(risk_budget, var_per_tonne, hedge_ratio, contract_tonnes=25):
    """Estimate inventory capacity and whole FCPO lots under a VaR budget."""
    inputs = (risk_budget, var_per_tonne, hedge_ratio, contract_tonnes)
    if not all(math.isfinite(float(value)) for value in inputs):
        raise ValueError("Risk-budget inputs must be finite.")
    if risk_budget <= 0 or contract_tonnes <= 0:
        raise ValueError("Risk budget and contract size must be positive.")
    if var_per_tonne < 0 or not 0 <= hedge_ratio <= 1.5:
        raise ValueError("VaR must be nonnegative and hedge ratio within [0, 1.5].")
    if var_per_tonne == 0:
        return {"inventory_tonnes": None, "contracts": None, "hedge_ratio": hedge_ratio}
    inventory = risk_budget / var_per_tonne
    contracts = math.floor(inventory * hedge_ratio / contract_tonnes)
    return {
        "inventory_tonnes": inventory,
        "contracts": contracts,
        "hedge_ratio": hedge_ratio,
    }
