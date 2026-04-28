"""
Módulo de perfil de riesgo — Cuestionario adaptativo
Detecta: perfil de riesgo, horizonte, ingresos, tolerancia a pérdidas, objetivos
"""

import streamlit as st


# ─── Configuración de preguntas ────────────────────────────────────────────────
QUESTIONS = [
    {
        "id": "age",
        "title": "¿Cuál es tu rango de edad?",
        "hint": "Influye en tu horizonte de inversión y tolerancia al riesgo.",
        "type": "radio",
        "options": [
            ("18–30 años", 3),
            ("31–45 años", 2),
            ("46–60 años", 1),
            ("Más de 60 años", 0),
        ],
    },
    {
        "id": "objective",
        "title": "¿Cuál es tu principal objetivo de inversión?",
        "hint": "Esto define qué tipo de activos priorizaremos.",
        "type": "radio",
        "options": [
            ("Preservar el capital, aunque pierda poder adquisitivo", 0),
            ("Generar ingresos pasivos estables (dividendos, cupones)", 1),
            ("Hacer crecer el capital moderadamente con bajo riesgo", 2),
            ("Maximizar el crecimiento a largo plazo, asumiendo volatilidad", 3),
        ],
    },
    {
        "id": "horizon",
        "title": "¿En cuánto tiempo necesitás el dinero?",
        "hint": "Mayor horizonte = mayor tolerancia al riesgo.",
        "type": "radio",
        "options": [
            ("Menos de 1 año", 0),
            ("1 a 3 años", 1),
            ("3 a 7 años", 2),
            ("Más de 7 años", 3),
        ],
    },
    {
        "id": "loss_tolerance",
        "title": "Si tu cartera cayera un 20% en 3 meses, ¿qué harías?",
        "hint": "Este escenario ocurre con frecuencia en mercados volátiles.",
        "type": "radio",
        "options": [
            ("Vendería todo para no perder más", 0),
            ("Vendería una parte para reducir exposición", 1),
            ("No haría nada, esperaría la recuperación", 2),
            ("Aprovecharía para comprar más a precio bajo", 3),
        ],
    },
    {
        "id": "income_stability",
        "title": "¿Cómo calificarías la estabilidad de tus ingresos?",
        "hint": "Ingresos estables permiten asumir más riesgo en inversiones.",
        "type": "radio",
        "options": [
            ("Muy inestables o sin ingresos fijos", 0),
            ("Algo variables, dependo de comisiones o proyectos", 1),
            ("Relativamente estables (relación de dependencia)", 2),
            ("Muy estables, tengo múltiples fuentes de ingresos", 3),
        ],
    },
    {
        "id": "experience",
        "title": "¿Cuál es tu experiencia invirtiendo?",
        "hint": "Mayor experiencia ayuda a tomar mejores decisiones bajo presión.",
        "type": "radio",
        "options": [
            ("Ninguna, soy principiante total", 0),
            ("Básica, he invertido en plazos fijos o fondos comunes", 1),
            ("Intermedia, conozco acciones, bonos y ETF", 2),
            ("Avanzada, opero activamente o conozco derivados", 3),
        ],
    },
    {
        "id": "emergency_fund",
        "title": "¿Contás con un fondo de emergencia separado?",
        "hint": "Invertir sin fondo de emergencia aumenta el riesgo real.",
        "type": "radio",
        "options": [
            ("No tengo ningún ahorro de emergencia", 0),
            ("Tengo para menos de 3 meses de gastos", 1),
            ("Tengo entre 3 y 6 meses de gastos", 2),
            ("Tengo más de 6 meses de gastos cubiertos", 3),
        ],
    },
]

CAPITAL_QUESTION = {
    "id": "capital",
    "title": "¿Cuánto capital querés invertir? (en USD)",
    "hint": "Podés indicar un monto aproximado. No necesitás ser exacto.",
}

HORIZON_MAP = {
    "Menos de 1 año": 1,
    "1 a 3 años": 2,
    "3 a 7 años": 5,
    "Más de 7 años": 10,
}


def _score_to_profile(score: int, max_score: int) -> str:
    ratio = score / max_score
    if ratio < 0.40:
        return "conservador"
    elif ratio < 0.70:
        return "moderado"
    else:
        return "agresivo"


def render_profiler() -> dict | None:
    """
    Renderiza el cuestionario multi-paso.
    Retorna un dict con el perfil completo o None si no está completo.
    """
    answers = st.session_state.get("answers", {})
    total_q = len(QUESTIONS) + 1  # +1 por la pregunta de capital

    # ── Progreso visual ────────────────────────────────────────────────────────
    answered = len(answers)
    dots_html = ""
    for i in range(total_q):
        if i < answered:
            dots_html += '<div class="step-dot done"></div>'
        elif i == answered:
            dots_html += '<div class="step-dot active"></div>'
        else:
            dots_html += '<div class="step-dot"></div>'

    st.markdown(f'<div class="step-progress">{dots_html}</div>', unsafe_allow_html=True)

    # Determinar la pregunta actual
    current_idx = len([k for k in answers if k != "capital"])

    # ── Mostrar preguntas respondidas (colapsadas) ─────────────────────────────
    if answered > 0:
        with st.expander(f"✅ {answered} pregunta(s) respondida(s) — clic para revisar"):
            for q in QUESTIONS:
                if q["id"] in answers:
                    val = answers[q["id"]]
                    opt_label = next(
                        (lbl for lbl, _ in q["options"] if lbl == val), val
                    )
                    st.markdown(
                        f"**{q['title']}**  \n`{opt_label}`",
                        unsafe_allow_html=False,
                    )
            if "capital" in answers:
                if answers.get("currency_input") == "ARS":
                    rate = answers.get("exchange_rate", 1)
                    orig = answers.get("capital_original", 0)
                    st.markdown(f"**Capital a invertir:** `$ {orig:,.0f} ARS` ≈ `USD {answers['capital']:,.0f}`")
                else:
                    st.markdown(f"**Capital a invertir:** `USD {answers['capital']:,.0f}`")

    # ── Preguntas regulares ────────────────────────────────────────────────────
    if current_idx < len(QUESTIONS):
        q = QUESTIONS[current_idx]
        st.markdown(f"""
        <div class="profiler-card">
            <h3>Pregunta {current_idx + 1} de {total_q}</h3>
            <h3>{q['title']}</h3>
            <p class="hint">{q['hint']}</p>
        </div>
        """, unsafe_allow_html=True)

        col_q, _ = st.columns([2, 1])
        with col_q:
            option_labels = [o[0] for o in q["options"]]
            selected = st.radio(
                label=q["title"],
                options=option_labels,
                key=f"radio_{q['id']}",
                label_visibility="collapsed",
            )

            if st.button("Siguiente →", key=f"next_{q['id']}", use_container_width=False):
                answers[q["id"]] = selected
                st.session_state.answers = answers
                st.rerun()

        return None

    # ── Pregunta de capital ────────────────────────────────────────────────────
    if "capital" not in answers:
        st.markdown(f"""
        <div class="profiler-card">
            <h3>Pregunta {total_q} de {total_q}</h3>
            <h3>¿Cuánto capital querés invertir y en qué moneda?</h3>
            <p class="hint">Indicá el monto y la moneda. Si invertís en pesos, ingresá el tipo de cambio actual.</p>
        </div>
        """, unsafe_allow_html=True)

        col_q, _ = st.columns([2, 1])
        with col_q:
            currency = st.radio(
                "¿En qué moneda invertís?",
                options=["USD (dólares)", "ARS (pesos)"],
                key="currency_radio",
                horizontal=True,
            )

            if "ARS" in currency:
                capital_ars = st.number_input(
                    "Capital en pesos argentinos ($)",
                    min_value=1_000,
                    max_value=1_000_000_000,
                    value=1_000_000,
                    step=50_000,
                    key="capital_ars_input",
                )
                exchange_rate = st.number_input(
                    "Tipo de cambio (ARS por 1 USD)",
                    min_value=100,
                    max_value=99_999,
                    value=1_100,
                    step=50,
                    key="exchange_rate_input",
                )
                capital_usd = capital_ars / exchange_rate
                st.caption(f"≈ USD {capital_usd:,.0f} al tipo $ {exchange_rate:,.0f} ARS/USD")
            else:
                capital_usd = st.number_input(
                    "Capital en USD",
                    min_value=100,
                    max_value=10_000_000,
                    value=10_000,
                    step=500,
                    key="capital_input",
                    label_visibility="collapsed",
                )
                capital_ars = None
                exchange_rate = None
                st.caption(f"≈ USD {capital_usd:,.0f}")

            if st.button("🎯 Ver mi cartera recomendada", key="finish_btn"):
                answers["capital"] = float(capital_usd)
                answers["currency_input"] = "ARS" if "ARS" in currency else "USD"
                answers["exchange_rate"] = float(exchange_rate) if exchange_rate else None
                answers["capital_original"] = float(capital_ars) if capital_ars else float(capital_usd)
                st.session_state.answers = answers
                st.rerun()

        return None

    # ── Todas las preguntas respondidas — calcular perfil ─────────────────────
    total_score = 0
    max_score = len(QUESTIONS) * 3

    horizon_label = answers.get("horizon", "3 a 7 años")
    horizon_years = HORIZON_MAP.get(horizon_label, 5)

    for q in QUESTIONS:
        raw_val = answers.get(q["id"])
        score_val = next((s for lbl, s in q["options"] if lbl == raw_val), 0)
        total_score += score_val

    risk_profile = _score_to_profile(total_score, max_score)
    capital = answers.get("capital", 10_000.0)

    # Extraer datos adicionales
    income_label = answers.get("income_stability", "Relativamente estables")
    loss_label   = answers.get("loss_tolerance", "No haría nada, esperaría la recuperación")
    objective    = answers.get("objective", "Hacer crecer el capital moderadamente con bajo riesgo")
    experience   = answers.get("experience", "Básica, he invertido en plazos fijos o fondos comunes")

    return {
        "risk_profile":      risk_profile,
        "risk_score":        total_score,
        "risk_max":          max_score,
        "horizon":           horizon_years,
        "capital":           capital,
        "income_stability":  income_label,
        "loss_tolerance":    loss_label,
        "objective":         objective,
        "experience":        experience,
        "age":               answers.get("age", "31–45 años"),
        "emergency_fund":    answers.get("emergency_fund", "Tengo entre 3 y 6 meses de gastos"),
        "currency_input":    answers.get("currency_input", "USD"),
        "exchange_rate":     answers.get("exchange_rate"),
        "capital_original":  answers.get("capital_original", capital),
        "raw_answers":       answers,
    }
