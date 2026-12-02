"""Portfolio eligibility rules for football betting analysis."""

from __future__ import annotations

import math
from typing import Any


PRIORITY_MIN_ODDS = 1.50
PRIORITY_MAX_ODDS = 2.20
PRIORITY_MIN_PROB = 0.55
PRIORITY_MIN_ROBUST_EV = 5.0
LONGSHOT_MIN_ODDS = 3.00
LONGSHOT_MIN_PROB = 0.30
LONGSHOT_MIN_ROBUST_EV = 10.0
LONGSHOT_STAKE_CAP = 0.25


def _selection_params(model_config: dict[str, Any] | None) -> dict[str, Any]:
    if not model_config:
        return {
            "max_picks": 6,
            "odds_min": PRIORITY_MIN_ODDS,
            "odds_max": PRIORITY_MAX_ODDS,
            "min_prob": PRIORITY_MIN_PROB,
            "min_robust_ev": PRIORITY_MIN_ROBUST_EV,
            "max_market_gap": 1.0,
            "allowed_markets": None,
            "max_per_match": 99,
            "max_per_market": 99,
            "allow_longshots": True,
        }
    sel = model_config.get("selection", {})
    prio = sel.get("priority", {})
    ls = sel.get("longshot_exception", {})
    min_rev = float(prio.get("min_robust_ev", 0.02))
    if min_rev < 1.0:
        min_rev *= 100.0
    allowed = sel.get("allowed_markets")
    return {
        "max_picks": int(sel.get("max_picks", 3)),
        "odds_min": float(prio.get("odds_min", 1.60)),
        "odds_max": float(prio.get("odds_max", 2.00)),
        "min_prob": float(prio.get("min_model_probability", 0.55)),
        "min_robust_ev": min_rev,
        "max_market_gap": float(sel.get("max_market_gap", 0.18)),
        "allowed_markets": set(allowed) if allowed else None,
        "max_per_match": int(sel.get("max_per_match", 1)),
        "max_per_market": int(sel.get("max_per_market", 2)),
        "allow_longshots": bool(ls.get("enabled", False)),
    }


def classify_candidate(candidate: dict[str, Any], params: dict[str, Any] | None = None) -> tuple[str, str]:
    """Classify a value candidate without allowing raw EV or extreme divergence to dominate."""
    p = params or _selection_params(None)
    odds = float(candidate["odds"])
    probability = float(candidate["model_prob"])
    robust_ev = float(candidate["robust_ev_percent"])
    market = candidate.get("market", "")
    implied = float(candidate.get("implied_prob", 1.0 / odds if odds > 0 else 1.0))
    raw_prob = float(candidate.get("raw_model_prob", probability))

    if p["allowed_markets"] is not None and market not in p["allowed_markets"]:
        return "excluido", f"Mercado {market} en observación (fuera del núcleo habilitado)."

    if (raw_prob - implied) > p["max_market_gap"]:
        return "excluido", f"Divergencia extrema vs mercado ({(raw_prob - implied)*100:.1f}% > {p['max_market_gap']*100:.0f}%)."

    if p["odds_min"] <= odds <= p["odds_max"] and probability >= p["min_prob"] and robust_ev >= p["min_robust_ev"]:
        return "prioritario", "Cumple cuota óptima, probabilidad, divergencia y EV robusto mínimos."

    if p["allow_longshots"] and odds >= LONGSHOT_MIN_ODDS and probability >= LONGSHOT_MIN_PROB and robust_ev >= LONGSHOT_MIN_ROBUST_EV:
        return "excepcional", "Cuota alta admitida solo como excepción robusta."

    if odds >= LONGSHOT_MIN_ODDS:
        return "excluido", "Cuota alta excluida por política de control de varianza."

    return "excluido", "No cumple los mínimos de selección probabilidad-primero."


def select_portfolio(
    candidates: list[dict[str, Any]],
    max_picks: int | None = None,
    model_config: dict[str, Any] | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return selected candidates and excluded candidates enforcing diversification and cap."""
    params = _selection_params(model_config)
    cap = max_picks if max_picks is not None else params["max_picks"]

    selected: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    prioritized: list[dict[str, Any]] = []
    exceptional: list[dict[str, Any]] = []

    for candidate in candidates:
        profile, reason = classify_candidate(candidate, params)
        candidate["selection_profile"] = profile
        candidate["selection_reason"] = reason
        if profile == "prioritario":
            prioritized.append(candidate)
        elif profile == "excepcional":
            exceptional.append(candidate)
        else:
            excluded.append(candidate)

    def sharpe_key(item: dict[str, Any]) -> tuple[float, float, float]:
        odds = max(float(item["odds"]), 1.01)
        sharpe = float(item["robust_ev_percent"]) / math.sqrt(max(odds - 1.0, 0.20))
        return (sharpe, float(item["model_prob"]), float(item["ev_percent"]))

    match_counts: dict[str, int] = {}
    market_counts: dict[str, int] = {}

    for item in sorted(prioritized, key=sharpe_key, reverse=True):
        m_key = str(item.get("match", id(item))).lower()
        mk_key = str(item.get("market", ""))
        if len(selected) >= cap:
            item["selection_profile"] = "excluido"
            item["selection_reason"] = f"Supera el tope máximo de {cap} picks por jornada."
            excluded.append(item)
            continue
        if match_counts.get(m_key, 0) >= params["max_per_match"]:
            item["selection_profile"] = "excluido"
            item["selection_reason"] = "Excluido por correlación (ya existe un pick en este partido)."
            excluded.append(item)
            continue
        if market_counts.get(mk_key, 0) >= params["max_per_market"]:
            item["selection_profile"] = "excluido"
            item["selection_reason"] = f"Excluido por concentración máxima de mercado ({params['max_per_market']})."
            excluded.append(item)
            continue
        selected.append(item)
        match_counts[m_key] = match_counts.get(m_key, 0) + 1
        market_counts[mk_key] = market_counts.get(mk_key, 0) + 1

    if len(selected) < cap and exceptional:
        pick = max(exceptional, key=sharpe_key)
        pick["stake_recommended_units"] = min(pick["stake_recommended_units"], LONGSHOT_STAKE_CAP)
        selected.append(pick)
        excluded.extend(item for item in exceptional if item is not pick)
    else:
        excluded.extend(exceptional)

    return selected, excluded
