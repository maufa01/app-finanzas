"""
Motor de construcción de carteras
Genera asignaciones diversificadas según perfil de riesgo,
con activos del mercado argentino e internacional.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any


# ─── Definición de activos ─────────────────────────────────────────────────────
ASSET_UNIVERSE: List[Dict[str, Any]] = [

    # ══ ACCIONES ARGENTINAS (BYMA) ════════════════════════════════════════════
    {
        "id": "ypf", "name": "YPF (YPFD)", "category": "Acciones ARG",
        "sub": "Energía", "ticker": "YPFD", "color": "#f0b429",
        "expected_return": 0.18, "volatility": 0.45, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "galicia", "name": "Banco Galicia (GGAL)", "category": "Acciones ARG",
        "sub": "Financiero", "ticker": "GGAL", "color": "#ef4444",
        "expected_return": 0.20, "volatility": 0.50, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "pamp", "name": "Pampa Energía (PAMP)", "category": "Acciones ARG",
        "sub": "Energía", "ticker": "PAMP", "color": "#dc2626",
        "expected_return": 0.18, "volatility": 0.45, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "cepu", "name": "Central Puerto (CEPU)", "category": "Acciones ARG",
        "sub": "Utilities", "ticker": "CEPU", "color": "#059669",
        "expected_return": 0.16, "volatility": 0.42, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "txar", "name": "Ternium Argentina (TXAR)", "category": "Acciones ARG",
        "sub": "Materiales", "ticker": "TXAR", "color": "#b45309",
        "expected_return": 0.17, "volatility": 0.43, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "macro", "name": "Banco Macro (BMA)", "category": "Acciones ARG",
        "sub": "Financiero", "ticker": "BMA", "color": "#f59e0b",
        "expected_return": 0.19, "volatility": 0.48, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },

    # ══ CEDEARS — TECH / CRECIMIENTO ══════════════════════════════════════════
    {
        "id": "meli_cedar", "name": "MercadoLibre CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "MELI", "color": "#3b82f6",
        "expected_return": 0.20, "volatility": 0.38, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "apple_cedar", "name": "Apple CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "AAPL", "color": "#6366f1",
        "expected_return": 0.12, "volatility": 0.25, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "msft_cedar", "name": "Microsoft CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "MSFT", "color": "#0ea5e9",
        "expected_return": 0.15, "volatility": 0.27, "risk_level": "medio-alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "googl_cedar", "name": "Alphabet (Google) CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "GOOGL", "color": "#4285f4",
        "expected_return": 0.14, "volatility": 0.29, "risk_level": "medio-alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "amzn_cedar", "name": "Amazon CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "AMZN", "color": "#ff9900",
        "expected_return": 0.17, "volatility": 0.34, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "nvda_cedar", "name": "NVIDIA CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "NVDA", "color": "#76b900",
        "expected_return": 0.28, "volatility": 0.58, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "tsla_cedar", "name": "Tesla CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "TSLA", "color": "#cc0000",
        "expected_return": 0.22, "volatility": 0.63, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "meta_cedar", "name": "Meta (Facebook) CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "META", "color": "#0668e1",
        "expected_return": 0.19, "volatility": 0.40, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "nflx_cedar", "name": "Netflix CEDEAR", "category": "CEDEARs",
        "sub": "Tecnología", "ticker": "NFLX", "color": "#e50914",
        "expected_return": 0.16, "volatility": 0.38, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },

    # ══ CEDEARS — VALOR / DEFENSIVOS ══════════════════════════════════════════
    {
        "id": "jpm_cedar", "name": "JP Morgan CEDEAR", "category": "CEDEARs",
        "sub": "Financiero", "ticker": "JPM", "color": "#004799",
        "expected_return": 0.13, "volatility": 0.25, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "ko_cedar", "name": "Coca-Cola CEDEAR", "category": "CEDEARs",
        "sub": "Consumo", "ticker": "KO", "color": "#f40000",
        "expected_return": 0.08, "volatility": 0.14, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "brkb_cedar", "name": "Berkshire Hathaway CEDEAR", "category": "CEDEARs",
        "sub": "Financiero", "ticker": "BRK.B", "color": "#92400e",
        "expected_return": 0.11, "volatility": 0.18, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "xom_cedar", "name": "Exxon Mobil CEDEAR", "category": "CEDEARs",
        "sub": "Energía", "ticker": "XOM", "color": "#b91c1c",
        "expected_return": 0.10, "volatility": 0.25, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "bac_cedar", "name": "Bank of America CEDEAR", "category": "CEDEARs",
        "sub": "Financiero", "ticker": "BAC", "color": "#1e40af",
        "expected_return": 0.12, "volatility": 0.27, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "dis_cedar", "name": "Disney CEDEAR", "category": "CEDEARs",
        "sub": "Consumo", "ticker": "DIS", "color": "#1a56db",
        "expected_return": 0.10, "volatility": 0.28, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },

    # ══ CEDEARS — ETFs ════════════════════════════════════════════════════════
    {
        "id": "spy_cedar", "name": "S&P 500 ETF (SPY) CEDEAR", "category": "ETFs",
        "sub": "Renta Variable USA", "ticker": "SPY", "color": "#10d98a",
        "expected_return": 0.11, "volatility": 0.17, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "qqq_cedar", "name": "Nasdaq 100 ETF (QQQ) CEDEAR", "category": "ETFs",
        "sub": "Tecnología USA", "ticker": "QQQ", "color": "#8b5cf6",
        "expected_return": 0.14, "volatility": 0.22, "risk_level": "medio-alto",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "eem_cedar", "name": "Emergentes ETF (EEM) CEDEAR", "category": "ETFs",
        "sub": "Emergentes", "ticker": "EEM", "color": "#f97316",
        "expected_return": 0.09, "volatility": 0.20, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "gld_cedar", "name": "Oro ETF (GLD) CEDEAR", "category": "ETFs",
        "sub": "Commodities", "ticker": "GLD", "color": "#fbbf24",
        "expected_return": 0.06, "volatility": 0.14, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "tlt_cedar", "name": "Bonos Tesoro USA (TLT) CEDEAR", "category": "ETFs",
        "sub": "Renta Fija USA", "ticker": "TLT", "color": "#38bdf8",
        "expected_return": 0.04, "volatility": 0.12, "risk_level": "bajo",
        "currency": "USD", "market": "BYMA / NASDAQ",
    },
    {
        "id": "arkk_cedar", "name": "ARK Innovation ETF CEDEAR", "category": "ETFs",
        "sub": "Tecnología USA", "ticker": "ARKK", "color": "#7c3aed",
        "expected_return": 0.16, "volatility": 0.58, "risk_level": "alto",
        "currency": "USD", "market": "BYMA / NYSE",
    },

    # ══ BONOS SOBERANOS ARGENTINOS ════════════════════════════════════════════
    {
        "id": "al30", "name": "Bono Soberano AL30 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "AL30", "color": "#06b6d4",
        "expected_return": 0.10, "volatility": 0.18, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "gd30", "name": "Bono Global GD30 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "GD30", "color": "#0891b2",
        "expected_return": 0.11, "volatility": 0.20, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "lecap", "name": "Letras del Tesoro (LECAPs)", "category": "Bonos",
        "sub": "Tesoro ARG", "ticker": "LECAP", "color": "#22c55e",
        "expected_return": 0.07, "volatility": 0.05, "risk_level": "bajo",
        "currency": "ARS", "market": "BYMA",
    },

    # ══ OBLIGACIONES NEGOCIABLES (ONs) ════════════════════════════════════════
    {
        "id": "ob_corp", "name": "ON Corporativas (Mix)", "category": "ONs",
        "sub": "Corporativo", "ticker": "ON-MIX", "color": "#14b8a6",
        "expected_return": 0.08, "volatility": 0.08, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "ypf_on", "name": "YPF ON USD (YCA6O)", "category": "ONs",
        "sub": "Energía", "ticker": "YCA6O", "color": "#d97706",
        "expected_return": 0.095, "volatility": 0.10, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "pampa_on", "name": "Pampa Energía ON USD", "category": "ONs",
        "sub": "Energía", "ticker": "MGC2O", "color": "#b45309",
        "expected_return": 0.09, "volatility": 0.10, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "pae_on", "name": "Pan American Energy ON", "category": "ONs",
        "sub": "Energía", "ticker": "PC3HO", "color": "#0284c7",
        "expected_return": 0.085, "volatility": 0.09, "risk_level": "bajo",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "telecom_on", "name": "Telecom Argentina ON", "category": "ONs",
        "sub": "Telecomunicaciones", "ticker": "TLC1O", "color": "#7c3aed",
        "expected_return": 0.08, "volatility": 0.08, "risk_level": "bajo",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "arcor_on", "name": "ARCOR ON USD", "category": "ONs",
        "sub": "Consumo", "ticker": "RCA2O", "color": "#be185d",
        "expected_return": 0.085, "volatility": 0.09, "risk_level": "bajo",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "irsa_on", "name": "IRSA ON USD", "category": "ONs",
        "sub": "Real Estate", "ticker": "IRCFO", "color": "#9f1239",
        "expected_return": 0.09, "volatility": 0.11, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA",
    },

    # ══ ACCIONES ARG — AMPLIADO ═══════════════════════════════════════════════
    {
        "id": "alua", "name": "Aluar (ALUA)", "category": "Acciones ARG",
        "sub": "Materiales", "ticker": "ALUA", "color": "#8b5cf6",
        "expected_return": 0.17, "volatility": 0.42, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "loma", "name": "Loma Negra (LOMA)", "category": "Acciones ARG",
        "sub": "Materiales", "ticker": "LOMA", "color": "#92400e",
        "expected_return": 0.16, "volatility": 0.40, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "tgsu2", "name": "Transp. Gas del Sur (TGSU2)", "category": "Acciones ARG",
        "sub": "Utilities", "ticker": "TGSU2", "color": "#0284c7",
        "expected_return": 0.18, "volatility": 0.43, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "tgno4", "name": "Transp. Gas del Norte (TGNO4)", "category": "Acciones ARG",
        "sub": "Utilities", "ticker": "TGNO4", "color": "#0369a1",
        "expected_return": 0.17, "volatility": 0.42, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "bbar", "name": "BBVA Argentina (BBAR)", "category": "Acciones ARG",
        "sub": "Financiero", "ticker": "BBAR", "color": "#1d4ed8",
        "expected_return": 0.20, "volatility": 0.50, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "supv", "name": "Grupo Supervielle (SUPV)", "category": "Acciones ARG",
        "sub": "Financiero", "ticker": "SUPV", "color": "#7c3aed",
        "expected_return": 0.19, "volatility": 0.48, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "harg", "name": "Holcim Argentina (HARG)", "category": "Acciones ARG",
        "sub": "Materiales", "ticker": "HARG", "color": "#78716c",
        "expected_return": 0.15, "volatility": 0.38, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "mirg", "name": "Mirgor (MIRG)", "category": "Acciones ARG",
        "sub": "Tecnología", "ticker": "MIRG", "color": "#be185d",
        "expected_return": 0.18, "volatility": 0.45, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },
    {
        "id": "cres", "name": "Cresud (CRES)", "category": "Acciones ARG",
        "sub": "Agro / Real Estate", "ticker": "CRES", "color": "#15803d",
        "expected_return": 0.17, "volatility": 0.44, "risk_level": "alto",
        "currency": "ARS", "market": "BYMA",
    },

    # ══ CEDEARS — CALIDAD / CONSUMO / SALUD ══════════════════════════════════
    {
        "id": "v_cedar", "name": "Visa CEDEAR", "category": "CEDEARs",
        "sub": "Financiero", "ticker": "V", "color": "#2563eb",
        "expected_return": 0.13, "volatility": 0.20, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "ma_cedar", "name": "Mastercard CEDEAR", "category": "CEDEARs",
        "sub": "Financiero", "ticker": "MA", "color": "#b91c1c",
        "expected_return": 0.14, "volatility": 0.21, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "mcd_cedar", "name": "McDonald's CEDEAR", "category": "CEDEARs",
        "sub": "Consumo", "ticker": "MCD", "color": "#ca8a04",
        "expected_return": 0.09, "volatility": 0.16, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "nke_cedar", "name": "Nike CEDEAR", "category": "CEDEARs",
        "sub": "Consumo", "ticker": "NKE", "color": "#4b5563",
        "expected_return": 0.11, "volatility": 0.22, "risk_level": "medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "pfe_cedar", "name": "Pfizer CEDEAR", "category": "CEDEARs",
        "sub": "Salud", "ticker": "PFE", "color": "#0891b2",
        "expected_return": 0.07, "volatility": 0.18, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },
    {
        "id": "wmt_cedar", "name": "Walmart CEDEAR", "category": "CEDEARs",
        "sub": "Consumo", "ticker": "WMT", "color": "#047857",
        "expected_return": 0.09, "volatility": 0.14, "risk_level": "bajo-medio",
        "currency": "USD", "market": "BYMA / NYSE",
    },

    # ══ BONOS SOBERANOS — SERIE COMPLETA ═════════════════════════════════════
    {
        "id": "al29", "name": "Bono Soberano AL29 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "AL29", "color": "#22d3ee",
        "expected_return": 0.10, "volatility": 0.17, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "al35", "name": "Bono Soberano AL35 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "AL35", "color": "#67e8f9",
        "expected_return": 0.11, "volatility": 0.19, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "gd35", "name": "Bono Global GD35 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "GD35", "color": "#0e7490",
        "expected_return": 0.12, "volatility": 0.22, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "gd38", "name": "Bono Global GD38 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "GD38", "color": "#155e75",
        "expected_return": 0.13, "volatility": 0.24, "risk_level": "medio",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "gd41", "name": "Bono Global GD41 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "GD41", "color": "#164e63",
        "expected_return": 0.14, "volatility": 0.26, "risk_level": "medio-alto",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "gd46", "name": "Bono Global GD46 (USD)", "category": "Bonos",
        "sub": "Soberano ARG", "ticker": "GD46", "color": "#1e3a5f",
        "expected_return": 0.15, "volatility": 0.28, "risk_level": "medio-alto",
        "currency": "USD", "market": "BYMA",
    },

    # ══ FCI ═══════════════════════════════════════════════════════════════════
    {
        "id": "fci_renta_fija", "name": "FCI Renta Fija ARS", "category": "FCI",
        "sub": "Renta Fija ARS", "ticker": "FCI-RF", "color": "#16a34a",
        "expected_return": 0.08, "volatility": 0.04, "risk_level": "mínimo",
        "currency": "ARS", "market": "FCI",
    },
    {
        "id": "fci_dolar_linked", "name": "FCI Dólar Linked", "category": "FCI",
        "sub": "Dólar Linked", "ticker": "FCI-DL", "color": "#166534",
        "expected_return": 0.06, "volatility": 0.06, "risk_level": "muy bajo",
        "currency": "ARS/USD", "market": "FCI",
    },

    # ══ DÓLAR MEP / CASH ══════════════════════════════════════════════════════
    {
        "id": "mep", "name": "Dólar MEP (USD)", "category": "Dólar MEP",
        "sub": "Reserva de valor", "ticker": "USD-MEP", "color": "#64748b",
        "expected_return": 0.00, "volatility": 0.08, "risk_level": "muy bajo",
        "currency": "USD", "market": "BYMA",
    },
    {
        "id": "cash", "name": "Cash / Fondo Money Market", "category": "Cash",
        "sub": "Liquidez", "ticker": "MM", "color": "#94a3b8",
        "expected_return": 0.04, "volatility": 0.01, "risk_level": "mínimo",
        "currency": "ARS/USD", "market": "FCI",
    },
]

# ─── Plantillas de cartera por perfil ─────────────────────────────────────────
PORTFOLIO_TEMPLATES = {
    # ── 9 activos: renta fija + cobertura dólar + equity mínimo ──────────────
    "conservador": {
        "expected_cagr": 0.065,
        "expected_volatility": 0.09,
        "description": "Prioriza la preservación del capital y la cobertura cambiaria.",
        "allocations": {
            "mep":          0.15,   # cobertura USD
            "lecap":        0.15,   # tasa ARS corto plazo
            "ypf_on":       0.13,   # ON USD corporativa
            "ob_corp":      0.10,   # ON USD diversificada
            "al30":         0.10,   # bono soberano USD
            "cash":         0.10,   # liquidez inmediata
            "tlt_cedar":    0.10,   # bonos Tesoro USA (hedge tasa)
            "spy_cedar":    0.10,   # equity defensivo S&P 500
            "gld_cedar":    0.07,   # oro (cobertura inflación)
        },
    },
    # ── 11 activos: ETF-core + exposición ARG selectiva + renta fija ─────────
    "moderado": {
        "expected_cagr": 0.105,
        "expected_volatility": 0.16,
        "description": "Equilibrio entre crecimiento global y exposición al mercado local.",
        "allocations": {
            "spy_cedar":    0.20,   # mercado USA core
            "qqq_cedar":    0.13,   # tecnología USA
            "meli_cedar":   0.09,   # tech LatAm / ARG
            "msft_cedar":   0.08,   # calidad tech
            "v_cedar":      0.07,   # financiero global
            "mep":          0.08,   # cobertura USD
            "al30":         0.10,   # bono soberano USD
            "ypf_on":       0.08,   # ON corporativa
            "gld_cedar":    0.05,   # hedge
            "tgsu2":        0.07,   # utilities ARG
            "cash":         0.05,   # liquidez
        },
    },
    # ── 11 activos: crecimiento concentrado tech + acciones ARG de beta alta ──
    "agresivo": {
        "expected_cagr": 0.165,
        "expected_volatility": 0.28,
        "description": "Maximiza el crecimiento asumiendo alta volatilidad.",
        "allocations": {
            "qqq_cedar":    0.16,   # Nasdaq 100 core
            "nvda_cedar":   0.12,   # semiconductor / IA
            "meli_cedar":   0.10,   # LatAm tech
            "spy_cedar":    0.08,   # diversificación USA
            "meta_cedar":   0.08,   # big tech
            "tsla_cedar":   0.07,   # alto beta
            "ypf":          0.10,   # energía ARG
            "pamp":         0.08,   # utilities ARG
            "bbar":         0.07,   # financiero ARG
            "al30":         0.07,   # bono USD (ancla)
            "mep":          0.07,   # cobertura USD
        },
    },
}


def _adjust_for_horizon(allocations: dict, horizon: int) -> dict:
    """Ajusta ponderaciones según horizonte temporal."""
    adjusted = dict(allocations)

    if horizon <= 2:
        factor = 0.8
        risky = ["ypf", "galicia", "pamp", "cepu", "macro", "txar",
                 "alua", "loma", "tgsu2", "tgno4", "bbar", "supv", "harg", "mirg", "cres",
                 "qqq_cedar", "meli_cedar", "nvda_cedar", "tsla_cedar",
                 "meta_cedar", "amzn_cedar", "arkk_cedar", "nke_cedar"]
        for a in risky:
            if a in adjusted:
                adjusted[a] *= factor
        diff = sum(allocations.values()) - sum(adjusted.values())
        if "cash" in adjusted:
            adjusted["cash"] += diff * 0.6
        if "mep" in adjusted:
            adjusted["mep"] += diff * 0.4

    elif horizon >= 7:
        factor = 1.2
        growth = ["spy_cedar", "qqq_cedar", "meli_cedar", "msft_cedar",
                  "nvda_cedar", "googl_cedar", "v_cedar", "ma_cedar",
                  "tgsu2", "bbar", "alua", "cres"]
        for a in growth:
            if a in adjusted:
                adjusted[a] = min(adjusted[a] * factor, 0.30)
        if "cash" in adjusted:
            adjusted["cash"] *= 0.5
        if "mep" in adjusted:
            adjusted["mep"] *= 0.8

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
    total_rest = sum(v for k, v in adjusted.items() if k != "cash")
    for k in adjusted:
        if k != "cash":
            adjusted[k] *= (1 - cash_boost) / (total_rest / sum(adjusted.values()))
    total = sum(adjusted.values())
    return {k: v / total for k, v in adjusted.items()}


def build_portfolio(profile: dict) -> dict:
    """Construye la cartera personalizada según el perfil del inversor."""
    risk = profile["risk_profile"]
    template = PORTFOLIO_TEMPLATES[risk]
    allocations = dict(template["allocations"])

    horizon = profile.get("horizon", 5)
    allocations = _adjust_for_horizon(allocations, horizon)

    has_emergency = "más de 3" in profile.get("emergency_fund", "").lower() or \
                    "6 meses" in profile.get("emergency_fund", "").lower()
    allocations = _adjust_for_emergency(allocations, has_emergency)

    asset_lookup = {a["id"]: a for a in ASSET_UNIVERSE}
    positions = []
    for asset_id, weight in allocations.items():
        if asset_id in asset_lookup and weight > 0.001:
            asset = dict(asset_lookup[asset_id])
            asset["weight"] = round(weight, 4)
            positions.append(asset)

    positions.sort(key=lambda x: x["weight"], reverse=True)

    expected_cagr = sum(p["weight"] * p["expected_return"] for p in positions)
    expected_vol  = sum(p["weight"] * p["volatility"]      for p in positions)

    category_exposure: Dict[str, float] = {}
    for p in positions:
        cat = p["category"]
        category_exposure[cat] = category_exposure.get(cat, 0) + p["weight"]

    sector_exposure: Dict[str, float] = {}
    for p in positions:
        sub = p["sub"]
        sector_exposure[sub] = sector_exposure.get(sub, 0) + p["weight"]

    currency_exposure: Dict[str, float] = {}
    for p in positions:
        cur = p["currency"]
        currency_exposure[cur] = currency_exposure.get(cur, 0) + p["weight"]

    return {
        "risk_profile":        risk,
        "positions":           positions,
        "expected_cagr":       round(expected_cagr, 4),
        "expected_volatility": round(expected_vol, 4),
        "category_exposure":   category_exposure,
        "sector_exposure":     sector_exposure,
        "currency_exposure":   currency_exposure,
        "description":         template["description"],
        "profile":             profile,
    }
