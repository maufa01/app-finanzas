"""
FinanzasIA — Asesor Financiero Inteligente
Aplicación principal Streamlit
"""

import streamlit as st
from modules.ui_config import apply_custom_css, render_header, render_footer
from modules.profiler import render_profiler
from modules.portfolio import build_portfolio
from modules.charts import render_pie_chart, render_evolution_chart, render_allocation_table
from modules.simulator import simulate_portfolio
from modules.ai_advisor import get_ai_analysis, get_rebalancing_advice

# ─── Configuración de página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="FinanzasIA · Asesor Inteligente",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_custom_css()

# ─── Estado global ─────────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "step": "intro",          # intro | profiling | results
        "profile": None,
        "portfolio": None,
        "simulation": None,
        "ai_analysis": None,
        "answers": {},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─── Routing ───────────────────────────────────────────────────────────────────
render_header()

step = st.session_state.step

# ══════════════════════════════════════════════════════════════════════════════
# PASO 1 — INTRO
# ══════════════════════════════════════════════════════════════════════════════
if step == "intro":
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        st.markdown("""
        <div class="hero-card">
            <div class="hero-icon">📊</div>
            <h1 class="hero-title">Tu asesor financiero<br>con inteligencia artificial</h1>
            <p class="hero-subtitle">
                Respondé algunas preguntas sobre tus objetivos y tolerancia al riesgo.<br>
                La IA analizará tu perfil y te recomendará una cartera diversificada,<br>
                con explicaciones detalladas y alertas de sobreexposición.
            </p>
            <div class="feature-grid">
                <div class="feature-item">🎯 Perfil de riesgo personalizado</div>
                <div class="feature-item">💼 Cartera teórica diversificada</div>
                <div class="feature-item">🤖 Análisis con IA</div>
                <div class="feature-item">📈 Simulación de evolución</div>
                <div class="feature-item">⚠️ Alertas de sobreexposición</div>
                <div class="feature-item">🔄 Sugerencias de rebalanceo</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🚀 Comenzar mi análisis", key="start_btn", use_container_width=True):
            st.session_state.step = "profiling"
            st.rerun()

        st.markdown("""
        <p class="disclaimer">
        ⚠️ Esta aplicación es solo educativa y no constituye asesoramiento financiero profesional.
        Consultá siempre con un asesor habilitado antes de invertir.
        </p>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PASO 2 — CUESTIONARIO
# ══════════════════════════════════════════════════════════════════════════════
elif step == "profiling":
    profile_data = render_profiler()

    if profile_data:
        st.session_state.profile = profile_data
        with st.spinner("🤖 Analizando tu perfil y construyendo tu cartera..."):
            portfolio = build_portfolio(profile_data)
            st.session_state.portfolio = portfolio

            simulation = simulate_portfolio(
                portfolio,
                years=profile_data["horizon"],
                initial_capital=profile_data["capital"],
            )
            st.session_state.simulation = simulation

        st.session_state.step = "results"
        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# PASO 3 — RESULTADOS
# ══════════════════════════════════════════════════════════════════════════════
elif step == "results":
    profile   = st.session_state.profile
    portfolio = st.session_state.portfolio
    simulation = st.session_state.simulation

    # ── Encabezado de resultados ──────────────────────────────────────────────
    risk_colors = {"conservador": "#22c55e", "moderado": "#f59e0b", "agresivo": "#ef4444"}
    risk_emojis = {"conservador": "🟢", "moderado": "🟡", "agresivo": "🔴"}
    rc = risk_colors.get(profile["risk_profile"], "#60a5fa")
    re = risk_emojis.get(profile["risk_profile"], "🔵")

    st.markdown(f"""
    <div class="results-header">
        <div class="profile-badge" style="border-color:{rc}; color:{rc};">
            {re} Perfil <strong>{profile['risk_profile'].upper()}</strong>
        </div>
        <h2 class="results-title">Tu cartera recomendada</h2>
        <p class="results-sub">Horizonte: {profile['horizon']} años · Capital: ${profile['capital']:,.0f} USD</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Métricas clave ────────────────────────────────────────────────────────
    m1, m2, m3, m4 = st.columns(4)
    sim_data = simulation["scenarios"]["base"]
    total_end = sim_data[-1]
    total_gain = total_end - profile["capital"]
    cagr = portfolio["expected_cagr"]
    vol  = portfolio["expected_volatility"]

    with m1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Retorno anual esperado</div>
            <div class="metric-value" style="color:#22c55e;">{cagr*100:.1f}%</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Volatilidad estimada</div>
            <div class="metric-value" style="color:#f59e0b;">{vol*100:.1f}%</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Capital proyectado ({profile['horizon']}a)</div>
            <div class="metric-value" style="color:#60a5fa;">${total_end:,.0f}</div>
        </div>""", unsafe_allow_html=True)
    with m4:
        gain_color = "#22c55e" if total_gain >= 0 else "#ef4444"
        sign = "+" if total_gain >= 0 else ""
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">Ganancia proyectada</div>
            <div class="metric-value" style="color:{gain_color};">{sign}${total_gain:,.0f}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Gráficos principales ──────────────────────────────────────────────────
    col_pie, col_evo = st.columns([1, 1.6])

    with col_pie:
        st.markdown('<div class="section-title">📊 Distribución de cartera</div>', unsafe_allow_html=True)
        render_pie_chart(portfolio)

    with col_evo:
        st.markdown('<div class="section-title">📈 Evolución simulada</div>', unsafe_allow_html=True)
        # Sliders de supuestos
        with st.expander("⚙️ Ajustar supuestos de simulación"):
            col_s1, col_s2 = st.columns(2)
            with col_s1:
                custom_return = st.slider(
                    "Retorno anual (%)", min_value=-5, max_value=30,
                    value=int(cagr * 100), step=1, key="custom_return"
                )
            with col_s2:
                custom_vol = st.slider(
                    "Volatilidad (%)", min_value=1, max_value=40,
                    value=int(vol * 100), step=1, key="custom_vol"
                )

            if st.button("🔄 Recalcular simulación", key="recalc"):
                new_sim = simulate_portfolio(
                    portfolio,
                    years=profile["horizon"],
                    initial_capital=profile["capital"],
                    custom_cagr=custom_return / 100,
                    custom_vol=custom_vol / 100,
                )
                st.session_state.simulation = new_sim
                st.rerun()

        render_evolution_chart(simulation, profile["capital"], profile["horizon"])

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tabla de asignación ───────────────────────────────────────────────────
    st.markdown('<div class="section-title">📋 Detalle de activos</div>', unsafe_allow_html=True)
    render_allocation_table(portfolio, profile["capital"])

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Análisis IA ───────────────────────────────────────────────────────────
    st.markdown('<div class="section-title">🤖 Análisis del asesor IA</div>', unsafe_allow_html=True)

    col_ai1, col_ai2 = st.columns([3, 1])
    with col_ai2:
        run_ai = st.button("✨ Generar análisis IA", key="run_ai", use_container_width=True)
        if st.session_state.ai_analysis:
            clear_ai = st.button("🗑️ Limpiar análisis", key="clear_ai", use_container_width=True)
            if clear_ai:
                st.session_state.ai_analysis = None
                st.rerun()

    if run_ai:
        with st.spinner("🧠 La IA está analizando tu cartera..."):
            analysis = get_ai_analysis(profile, portfolio)
            st.session_state.ai_analysis = analysis
            st.rerun()

    if st.session_state.ai_analysis:
        analysis = st.session_state.ai_analysis

        tabs = st.tabs(["📝 Justificación", "⚠️ Alertas", "🔄 Rebalanceo", "💡 Consejos"])

        with tabs[0]:
            st.markdown(f'<div class="ai-response">{analysis["justification"]}</div>',
                        unsafe_allow_html=True)

        with tabs[1]:
            alerts = analysis.get("alerts", [])
            if alerts:
                for alert in alerts:
                    severity = alert.get("severity", "medium")
                    icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(severity, "🔵")
                    st.markdown(f"""
                    <div class="alert-card alert-{severity}">
                        <span class="alert-icon">{icon}</span>
                        <div>
                            <strong>{alert['title']}</strong><br>
                            <span>{alert['message']}</span>
                        </div>
                    </div>""", unsafe_allow_html=True)
            else:
                st.success("✅ No se detectaron alertas de sobreexposición significativas.")

        with tabs[2]:
            st.markdown(f'<div class="ai-response">{analysis["rebalancing"]}</div>',
                        unsafe_allow_html=True)

        with tabs[3]:
            st.markdown(f'<div class="ai-response">{analysis["tips"]}</div>',
                        unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="ai-placeholder">
            <div class="ai-placeholder-icon">🤖</div>
            <p>Hacé clic en <strong>"Generar análisis IA"</strong> para obtener una explicación 
            detallada de tu cartera, alertas de riesgo y recomendaciones personalizadas.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Botón reiniciar ───────────────────────────────────────────────────────
    col_r1, col_r2, col_r3 = st.columns([1, 1, 1])
    with col_r2:
        if st.button("🔁 Comenzar de nuevo", key="restart", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

render_footer()
