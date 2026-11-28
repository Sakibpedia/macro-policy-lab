"""Analytical engines bundled in Macro & Policy Lab.

Every engine is deterministic, offline and auditable.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any

def engine_inflation_monitor(data: dict[str, Any]) -> dict[str, Any]:
    """Inflation rates, core trends, volatility and a Phillips-curve proxy."""
    cpi = [float(v) for v in data["cpi"]]
    if len(cpi) < 2:
        raise ValueError("at least two CPI observations are required")
    rates = [(cpi[i] / cpi[i - 1] - 1) * 100 for i in range(1, len(cpi))]
    gap = [float(v) for v in data.get("output_gap", [0] * len(rates))]
    n = min(len(rates), len(gap))
    if n:
        mx = statistics.fmean(gap[:n]); my = statistics.fmean(rates[:n])
        den = sum((g - mx) ** 2 for g in gap[:n])
        phillips = sum((g - mx) * (r - my) for g, r in zip(gap[:n], rates[:n])) / den if den else 0.0
    else:
        phillips = 0.0
    return {"latest_inflation_pct": round(rates[-1], 3), "average_inflation_pct": round(statistics.fmean(rates), 3),
            "volatility": round(statistics.pstdev(rates), 3), "phillips_slope": round(phillips, 4)}

def insight_inflation_monitor(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: latest inflation is {result['latest_inflation_pct']}% with "
            f"volatility {result['volatility']}; the Phillips slope is {result['phillips_slope']}.")

def engine_labor_market_analyzer(data: dict[str, Any]) -> dict[str, Any]:
    """Wages, hours, labor share and participation diagnostics."""
    wages = [float(v) for v in data["wages"]]
    hours = [float(v) for v in data["hours"]]
    output = float(data["output"])
    if len(wages) != len(hours) or not wages:
        raise ValueError("wages and hours must be non-empty and aligned")
    wage_bill = sum(w * h for w, h in zip(wages, hours))
    growth = (wages[-1] / wages[0] - 1) * 100 if len(wages) > 1 else 0.0
    return {"wage_bill": round(wage_bill, 2), "labor_share": round(wage_bill / output, 4) if output else None,
            "wage_growth_pct": round(growth, 3), "average_hours": round(statistics.fmean(hours), 2)}

def insight_labor_market_analyzer(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the labor bill is {result['wage_bill']} with wage growth "
            f"{result['wage_growth_pct']}% and average hours {result['average_hours']}.")

def engine_growth_accounting(data: dict[str, Any]) -> dict[str, Any]:
    """Solow decomposition of output growth into capital, labor and TFP."""
    g_y = float(data["output_growth"])
    g_k = float(data["capital_growth"])
    g_l = float(data["labor_growth"])
    alpha = float(data.get("capital_share", 0.33))
    contribution_k = alpha * g_k
    contribution_l = (1 - alpha) * g_l
    tfp = g_y - contribution_k - contribution_l
    return {"capital_contribution": round(contribution_k, 4),
            "labor_contribution": round(contribution_l, 4),
            "tfp_residual": round(tfp, 4),
            "tfp_share": round(tfp / g_y, 4) if g_y else None}

def insight_growth_accounting(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: total factor productivity contributed {result['tfp_residual']} "
            f"percentage points of the observed growth.")

def engine_fiscal_sustainability(data: dict[str, Any]) -> dict[str, Any]:
    """Debt dynamics, snowball effect and the primary balance needed to stabilise debt."""
    debt = float(data["debt_gdp"])
    deficit = float(data["primary_deficit_gdp"])
    growth = float(data["growth"])
    interest = float(data["interest_rate"])
    snowball = (interest - growth) / (1 + growth) * debt
    change = deficit + snowball
    required_primary = -snowball
    return {"debt_gdp": debt, "annual_change_gdp": round(change, 4),
            "snowball_effect": round(snowball, 4),
            "required_primary_balance_gdp": round(required_primary, 4),
            "sustainable": change <= 0}

def insight_fiscal_sustainability(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    state = "sustainable" if result["sustainable"] else "unsustainable"
    return (f"AI analyst: debt dynamics are {state}; the primary balance needed to stabilise "
            f"debt is {result['required_primary_balance_gdp']}% of GDP.")

def engine_monetary_policy_sim(data: dict[str, Any]) -> dict[str, Any]:
    """Taylor-rule prescriptions and policy stance assessment."""
    inflation = float(data["inflation"])
    target = float(data.get("target", 2.0))
    gap = float(data.get("output_gap", 0.0))
    neutral = float(data.get("neutral_rate", 2.0))
    weight_gap = float(data.get("weight_gap", 0.5))
    prescribed = neutral + inflation + weight_gap * gap + 0.5 * (inflation - target)
    actual = float(data.get("policy_rate", prescribed))
    stance = "tight" if actual > prescribed else "loose" if actual < prescribed else "neutral"
    return {"prescribed_rate": round(prescribed, 3), "actual_rate": actual,
            "stance": stance, "gap_to_rule": round(actual - prescribed, 3)}

def insight_monetary_policy_sim(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the policy rate is {result['stance']} relative to the Taylor rule "
            f"by {result['gap_to_rule']} percentage points.")

def engine_exchange_rate_lab(data: dict[str, Any]) -> dict[str, Any]:
    """Purchasing-power-parity and uncovered-interest-parity benchmarks."""
    domestic = float(data["domestic_price"])
    foreign = float(data["foreign_price"])
    spot = float(data["spot"])
    domestic_rate = float(data.get("domestic_rate", 0.0))
    foreign_rate = float(data.get("foreign_rate", 0.0))
    ppp = domestic / foreign
    uip = spot * (1 + domestic_rate / 100) / (1 + foreign_rate / 100)
    return {"ppp_implied": round(ppp, 4), "spot": spot,
            "ppp_misalignment_pct": round((spot / ppp - 1) * 100, 3),
            "uip_implied_spot": round(uip, 4)}

def insight_exchange_rate_lab(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    mis = result["ppp_misalignment_pct"]
    state = "overvalued" if mis > 0 else "undervalued"
    return f"AI analyst: the currency looks {state} by {abs(mis)}% against PPP."

ENGINES: dict[str, dict[str, Any]] = {
    "inflation_monitor": {"title": 'Inflation Monitor', "desc": 'Inflation rates, core trends, volatility and a Phillips-curve proxy.', "analyze": engine_inflation_monitor, "insight": insight_inflation_monitor, "sample": {'cpi': [100, 101.5, 103, 104.2], 'output_gap': [-1, 0, 1, 1.5]}},
    "labor_market_analyzer": {"title": 'Labor Market Analyzer', "desc": 'Wages, hours, labor share and participation diagnostics.', "analyze": engine_labor_market_analyzer, "insight": insight_labor_market_analyzer, "sample": {'wages': [20, 21, 22], 'hours': [160, 158, 155], 'output': 12000}},
    "growth_accounting": {"title": 'Growth Accounting', "desc": 'Solow decomposition of output growth into capital, labor and TFP.', "analyze": engine_growth_accounting, "insight": insight_growth_accounting, "sample": {'output_growth': 5.0, 'capital_growth': 3.0, 'labor_growth': 1.5, 'capital_share': 0.33}},
    "fiscal_sustainability": {"title": 'Fiscal Sustainability', "desc": 'Debt dynamics, snowball effect and the primary balance needed to stabilise debt.', "analyze": engine_fiscal_sustainability, "insight": insight_fiscal_sustainability, "sample": {'debt_gdp': 90, 'primary_deficit_gdp': 2, 'growth': 2, 'interest_rate': 4}},
    "monetary_policy_sim": {"title": 'Monetary Policy Sim', "desc": 'Taylor-rule prescriptions and policy stance assessment.', "analyze": engine_monetary_policy_sim, "insight": insight_monetary_policy_sim, "sample": {'inflation': 5.0, 'target': 2.0, 'output_gap': -1.0, 'policy_rate': 3.0}},
    "exchange_rate_lab": {"title": 'Exchange Rate Lab', "desc": 'Purchasing-power-parity and uncovered-interest-parity benchmarks.', "analyze": engine_exchange_rate_lab, "insight": insight_exchange_rate_lab, "sample": {'domestic_price': 120, 'foreign_price': 100, 'spot': 1.1, 'domestic_rate': 4, 'foreign_rate': 2}},
}
