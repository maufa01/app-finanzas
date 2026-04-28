"""
Motor de construcción de carteras
Genera asignaciones diversificadas según perfil de riesgo,
con activos del mercado argentino e internacional.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any


# ─── Definición de activos ─────────────────────────────────────────────────────
ASSET_UNIVERSE: List[Dict[str, Any]] = [
    # ── Renta Variable Argentina ─────────────────────────────────────────
    {
        "id": "ypf",
        "name": "YPF (YPFD)",
        "category": "Acciones ARG",
        "sub": "Energía",
        "ticker": "YPFD",
        "color": "#f0b429",
        "expected_return": 0.18,
        "volatility": 0.45,
        "risk_level": "alto",
        "description": "Empresa líder en hidrocarburos en Argentina. Alta exposición al tipo de cambio.",
        "currency": "ARS",
        "market": "BYMA",
    },
    {
        "id": "galicia",
        "name": "Banco Galicia (GGAL)",
        "category": "Acciones ARG",
        "sub": "Financiero",
        "ticker": "GGAL",
        "color": "#ef4444",
        "expected_return": 0.20,
        "volatility": 0.50,
        "risk_level": "alto",
        "description": "Banco privado líder, con alta correlación al ciclo económico local.",
        "currency": "ARS",
        "market": "BYMA",
    },
    {
        "id": "meli_cedar",
        "name": "MercadoLibre CEDEAR",
        "category": "CEDEARs",
        "sub": "Tecnología",
        "ticker": "MELI",
        "color": "#3b82f6",
        "expected_return": 0.20,
        "volatility": 0.38,
        "risk_level": "alto",
        "description": "Líder en e-commerce y fintech en Latinoamérica. Cotiza en USD ajustado.",
        "currency": "USD",
        "market": "BYMA / NASDAQ",
    },
    {
        "id": "apple_cedar",
        "name": "Apple CEDEAR",
        "category": "CEDEARs",
        "sub": "Tecnología",
        "ticker": "AAPL",
        "color": "#6366f1",
        "expected_return": 0.12,
        "volatility": 0.25,
        "risk_level": "medio",
        "description": "Empresa de mayor capitalización mundial. Exposición a USD y economía global.",
        "currency": "USD",
        "market": "BYMA / NASDAQ",
    },
    # ── ETFs ─────────────────────────────────────────────────────────────
    {
        "id": "spy_cedar",
        "name": "S&P 500 ETF (SPY) CEDEAR",
        "category": "ETFs",
        "sub": "Renta Variable USA",
        "ticker": "SPY",
        "color": "#10d98a",
        "expected_return": 0.11,
        "volatility": 0.17,
        "risk_level": "medio",
        "description": "Replica las 500 empresas más grandes de EE.UU. Diversificación global máxima.",
        "currency": "USD",
        "market": "BYMA / NYSE",
    },
    {
        "id": "qqq_cedar",
        "name": "Nasdaq 100 ETF (QQQ) CEDEAR",
        "category": "ETFs",
        "sub": "Tecnología USA",
        "ticker": "QQQ",
        "color": "#8b5cf6",
        "expected_return": 0.14,
        "volatility": 0.22,
        "risk_level": "medio-alto",
        "description": "Replica las 100 empresas tecnológicas del Nasdaq. Mayor crecimiento, mayor volatilidad.",
        "currency": "USD",
        "market": "BYMA / NASDAQ",
    },
    {
        "id": "eem_cedar",
        "name": "Emergentes ETF (EEM) CEDEAR",
        "category": "ETFs",
        "sub": "Emergentes",
        "ticker": "EEM",
        "color": "#f97316",
        "expected_return": 0.09,
        "volatility": 0.20,
        "risk_level": "medio",
        "description": "Exposición a mercados emergentes de Asia, Latinoamérica y Europa del Este.",
        "currency": "USD",
        "market": "BYMA / NYSE",
    },
    # ── Bonos ─────────────────────────────────────────────────────────────
    {
        "id": "al30",
        "name": "Bono Soberano AL30 (USD)",
        "category": "Bonos",
        "sub": "Soberano ARG",
        "ticker": "AL30",
        "color": "#06b6d4",
        "expected_return": 0.10,
        "volatility": 0.18,
        "risk_level": "medio",
        "description": "Bono soberano argentino ley local. Renta en USD, riesgo país implícito.",
        "currency": "USD",
        "market": "BYMA",
    },
    {
        "id": "lecap",
        "name": "Letras del Tesoro (LECAPs)",
        "category": "Bonos",
        "sub": "Tesoro ARG",
        "ticker": "LECAP",
        "color": "#22c55e",
        "expected_return": 0.07,
        "volatility": 0.05,
        "risk_level": "bajo",
        "description": "Letras capitalizables en pesos. Alta liquidez, riesgo soberano en ARS.",
        "currency": "ARS",
        "market": "BYMA",
    },
    {
        "id": "ob_corp",
        "name": "Obligaciones Negociables Corp.",
        "category": "Bonos",
        "sub": "Corporativo",
        "ticker": "ON",
        "color": "#14b8a6",
        "expected_return": 0.08,
        "volatility": 0.08,
        "risk_level": "bajo-medio",
        "description": "Deuda corporativa de empresas como YPF, PAE, Tecpetrol. Renta en USD.",
        "currency": "USD",
        "market": "BYMA",
    },
    # ── Dólar MEP ──────────────────────────────────────────────────────────
    {
        "id": "mep",
        "name": "Dólar MEP (USD)",
        "category": "Dólar MEP",
        "sub": "Reserva de valor",
        "ticker": "USD-MEP",
        "color": "#64748b",
        "expected_return": 0.00,
        "volatility": 0.08,
        "risk_level": "muy bajo",
        "description": "Dólar financiero accesible legalmente. Cobertura cambiaria directa.",
        "currency": "USD",
        "market": "BYMA",
    },
    # ── Cash / Liquidez ───────────────────────────────────────────────────
    {
        "id": "cash",
        "name": "Cash / Fondo Money Market",
        "category": "Cash",
        "sub": "Liquidez",
        "ticker": "MM",
        "color": "#94a3b8",
        "expected_return": 0.04,
        "volatility": 0.01,
        "risk_level": "mínimo",
        "description": "Liquidez inmediata en fondos de corto plazo. Cobertura ante oportunidades.",
        "currency": "ARS/USD",
        "market": "FCI",
    },
]

# ─── Plantillas de cartera por perfil ─────────────────────────────────────────
PORTFOLIO_TEMPLATES = {
    "conservador": {
        "expected_cagr": 0.065,
        "expected_volatility": 0.09,
        "description": "Prioriza la preservación del capital y la liquidez.",
        "allocations": {
            "lecap":    0.20,
            "ob_corp":  0.15,
            "al30":     0.10,
            "mep":      0.25,
            "cash":     0.15,
            "spy_cedar": 0.10,
            "apple_cedar": 0.05,
        },
    },
    "moderado": {
        "expected_cagr": 0.105,
        "expected_volatility": 0.16,
        "description": "Equilibrio entre crecimiento y protección del capital.",
        "allocations": {
            "spy_cedar":   0.20,
            "qqq_cedar":   0.10,
            "meli_cedar":  0.08,
            "apple_cedar": 0.07,
            "al30":        0.12,
            "ob_corp":     0.10,
            "lecap":       0.08,
            "eem_cedar":   0.07,
            "mep":         0.10,
            "cash":        0.08,
        },
    },
    "agresivo": {
        "expected_cagr": 0.165,
        "expected_volatility": 0.28,
        "description": "Maximiza el crecimiento aceptando alta volatilidad.",
        "allocations": {
            "qqq_cedar":   0.18,
            "spy_cedar":   0.12,
            "meli_cedar":  0.12,
            "apple_cedar": 0.08,
            "eem_cedar":   0.08,
            "ypf":         0.10,
            "galicia":     0.08,
            "al30":        0.08,
            "ob_corp":     0.06,
            "mep":         0.05,
            "cash":        0.05,
        },
    },
}


def _adjust_for_horizon(allocations: dict, horizon: int) -> dict:
    """Ajusta ponderaciones según horizonte temporal."""
    adjusted = dict(allocations)

    if horizon <= 2:
        # Muy corto plazo: más cash y MEP, menos acciones
        factor = 0.8
        for risky in ["ypf", "galicia", "qqq_cedar", "meli_cedar"]:
            if risky in adjusted:
                adjusted[risky] *= factor
        # Redistribuir a cash/MEP
        diff = sum(allocations.values()) - sum(adjusted.values())
        if "cash" in adjusted:
            adjusted["cash"] += diff * 0.6
        if "mep" in adjusted:
            adjusted["mep"] += diff * 0.4

    elif horizon >= 7:
        # Largo plazo: más equity, menos cash
        factor = 1.2
        for growth in ["spy_cedar", "qqq_cedar", "meli_cedar"]:
            if growth in adjusted:
                adjusted[growth] = min(adjusted[growth] * factor, 0.30)
        if "cash" in adjusted:
            adjusted["cash"] *= 0.5
        if "mep" in adjusted:
            adjusted["mep"] *= 0.8

    # Renormalize
    total = sum(adjusted.values())
    return {k: v / total for k, v in adjusted.items()}


def _adjust_for_emergency(allocations: dict, has_emergency: bool) -> dict:
    """Si no tiene fondo de emergencia, aumenta cash."""
    if has_emergency:
        return allocations
    adjusted = dict(allocations)
    cash_boost = 0.05
    if "cash" in adjusted:
        adjusted["cash"] += cash_boost
    # Reducir proporcional al resto
    total_rest = sum(v for k, v in adjusted.items() if k != "cash")
    for k in adjusted:
        if k != "cash":
            adjusted[k] *= (1 - cash_boost) / (total_rest / sum(adjusted.values()))
    total = sum(adjusted.values())
    return {k: v / total for k, v in adjusted.items()}


def build_portfolio(profile: dict) -> dict:
    """
    Construye la cartera personalizada según el perfil del inversor.
    """
    risk = profile["risk_profile"]
    template = PORTFOLIO_TEMPLATES[risk]
    allocations = dict(template["allocations"])

    # Ajustes dinámicos
    horizon = profile.get("horizon", 5)
    allocations = _adjust_for_horizon(allocations, horizon)

    has_emergency = "más de 3" in profile.get("emergency_fund", "").lower() or \
                    "6 meses" in profile.get("emergency_fund", "").lower()
    allocations = _adjust_for_emergency(allocations, has_emergency)

    # Construir lista de activos con ponderaciones
    asset_lookup = {a["id"]: a for a in ASSET_UNIVERSE}
    positions = []
    for asset_id, weight in allocations.items():
        if asset_id in asset_lookup and weight > 0.001:
            asset = dict(asset_lookup[asset_id])
            asset["weight"] = round(weight, 4)
            positions.append(asset)

    # Ordenar por peso descendente
    positions.sort(key=lambda x: x["weight"], reverse=True)

    # Calcular métricas agregadas de cartera
    expected_cagr = sum(p["weight"] * p["expected_return"] for p in positions)
    expected_vol  = sum(p["weight"] * p["volatility"]      for p in positions)

    # Exposición por categoría
    category_exposure: Dict[str, float] = {}
    for p in positions:
        cat = p["category"]
        category_exposure[cat] = category_exposure.get(cat, 0) + p["weight"]

    # Exposición por sector
    sector_exposure: Dict[str, float] = {}
    for p in positions:
        sub = p["sub"]
        sector_exposure[sub] = sector_exposure.get(sub, 0) + p["weight"]

    # Exposición por moneda
    currency_exposure: Dict[str, float] = {}
    for p in positions:
        cur = p["currency"]
        currency_exposure[cur] = currency_exposure.get(cur, 0) + p["weight"]

    return {
        "risk_profile":       risk,
        "positions":          positions,
        "expected_cagr":      round(expected_cagr, 4),
        "expected_volatility": round(expected_vol, 4),
        "category_exposure":  category_exposure,
        "sector_exposure":    sector_exposure,
        "currency_exposure":  currency_exposure,
        "description":        template["description"],
        "profile":            profile,
    }
