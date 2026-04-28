"""
Módulo de visualizaciones con Plotly
Incluye: gráfico de torta, evolución temporal, tabla de asignación
"""

import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


# ─── Paleta de colores consistente ────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans, sans-serif", color="#94a3b8"),
    margin=dict(l=0, r=0, t=10, b=0),
)


def build_pie_figure(portfolio: dict) -> go.Figure:
    """Construye y devuelve la figura de torta sin renderizar."""
    positions = portfolio["positions"]
    labels  = [p["name"] for p in positions]
    values  = [round(p["weight"] * 100, 1) for p in positions]
    colors  = [p["color"] for p in positions]
    hovers  = [
        f"<b>{p['name']}</b><br>"
        f"Categoría: {p['category']}<br>"
        f"Peso: {p['weight']*100:.1f}%<br>"
        f"Retorno esperado: {p['expected_return']*100:.1f}%<br>"
        f"Volatilidad: {p['volatility']*100:.1f}%<br>"
        f"Mercado: {p['market']}"
        for p in positions
    ]
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.52,
        marker=dict(colors=colors, line=dict(color="#050810", width=2)),
        hovertemplate="%{customdata}<extra></extra>",
        customdata=hovers,
        textfont=dict(size=11, color="#eef2ff"),
        textinfo="percent",
        showlegend=True,
    )])
    fig.update_layout(
        **PLOTLY_LAYOUT,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
            font=dict(size=10, color="#94a3b8"),
            bgcolor="rgba(0,0,0,0)",
        ),
        annotations=[dict(
            text=f"<b>{portfolio['risk_profile'].upper()}</b>",
            x=0.5, y=0.5,
            font=dict(size=13, color="#eef2ff", family="Syne, sans-serif"),
            showarrow=False,
        )],
        height=380,
    )
    return fig


def render_pie_chart(portfolio: dict):
    """Gráfico de torta donut con distribución de cartera."""
    fig = build_pie_figure(portfolio)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def render_evolution_chart(simulation: dict, initial_capital: float, years: int,
                           show_mc_stats: bool = True):
    """Gráfico de evolución con escenarios y banda de Monte Carlo."""
    t     = simulation["years_axis"]
    sc    = simulation["scenarios"]
    mc    = simulation["monte_carlo"]
    summ  = simulation["summary"]

    fig = go.Figure()

    # ── Banda MC p10-p90 ──────────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t + t[::-1],
        y=mc["p90"] + mc["p10"][::-1],
        fill="toself",
        fillcolor="rgba(79,163,255,0.06)",
        line=dict(color="rgba(0,0,0,0)"),
        name="Rango P10-P90",
        hoverinfo="skip",
        showlegend=True,
    ))

    # ── Banda MC p25-p75 ──────────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t + t[::-1],
        y=mc["p75"] + mc["p25"][::-1],
        fill="toself",
        fillcolor="rgba(79,163,255,0.10)",
        line=dict(color="rgba(0,0,0,0)"),
        name="Rango P25-P75",
        hoverinfo="skip",
        showlegend=True,
    ))

    # ── Escenario pesimista ───────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t, y=sc["pesimista"],
        mode="lines",
        name="Pesimista",
        line=dict(color="#ef4444", width=1.5, dash="dot"),
        hovertemplate="Año %{x:.1f}: $%{y:,.0f}<extra>Pesimista</extra>",
    ))

    # ── Escenario base ────────────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t, y=sc["base"],
        mode="lines",
        name="Base",
        line=dict(color="#f0b429", width=2.5),
        hovertemplate="Año %{x:.1f}: $%{y:,.0f}<extra>Base</extra>",
    ))

    # ── Mediana MC ────────────────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t, y=mc["p50"],
        mode="lines",
        name="Mediana MC",
        line=dict(color="#4fa3ff", width=1.5, dash="dash"),
        hovertemplate="Año %{x:.1f}: $%{y:,.0f}<extra>Mediana MC</extra>",
    ))

    # ── Escenario optimista ───────────────────────────────────────────────────
    fig.add_trace(go.Scatter(
        x=t, y=sc["optimista"],
        mode="lines",
        name="Optimista",
        line=dict(color="#10d98a", width=1.5, dash="dot"),
        hovertemplate="Año %{x:.1f}: $%{y:,.0f}<extra>Optimista</extra>",
    ))

    # ── Línea de capital inicial ──────────────────────────────────────────────
    fig.add_hline(
        y=initial_capital,
        line_dash="dot",
        line_color="rgba(100,116,139,0.5)",
        line_width=1,
        annotation_text=f"Capital inicial: ${initial_capital:,.0f}",
        annotation_font=dict(size=10, color="#64748b"),
    )

    fig.update_layout(
        **PLOTLY_LAYOUT,
        xaxis=dict(
            title="Años",
            showgrid=True,
            gridcolor="rgba(99,120,180,0.08)",
            zeroline=False,
            tickfont=dict(size=10),
        ),
        yaxis=dict(
            title="Valor USD",
            showgrid=True,
            gridcolor="rgba(99,120,180,0.08)",
            zeroline=False,
            tickformat="$,.0f",
            tickfont=dict(size=10),
        ),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.15,
            xanchor="center",
            x=0.5,
            font=dict(size=10),
            bgcolor="rgba(0,0,0,0)",
        ),
        hovermode="x unified",
        height=380,
    )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ── Estadísticas MC (solo para perfiles que las toleran) ─────────────────
    if show_mc_stats:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Prob. de ganancia",
                f"{summ['prob_positive']*100:.0f}%",
                help="Probabilidad de terminar con más capital del inicial"
            )
        with col2:
            st.metric(
                "Prob. de duplicar",
                f"{summ['prob_double']*100:.0f}%",
                help="Probabilidad de duplicar el capital"
            )
        with col3:
            st.metric(
                "Prob. pérdida > 20%",
                f"{summ['prob_loss_20']*100:.0f}%",
                delta=f"Peor caso (P5): ${summ['worst_final']:,.0f}",
                delta_color="inverse",
                help="Probabilidad de perder más del 20%"
            )


def render_allocation_table(portfolio: dict, capital: float, currency_info: dict = None):
    """Tabla detallada de asignación de activos con botones de quitar por fila."""
    positions = portfolio["positions"]

    exchange_rate = currency_info.get("exchange_rate") if currency_info else None
    show_ars = bool(
        currency_info
        and currency_info.get("currency_input") == "ARS"
        and exchange_rate
    )

    tag_colors = {
        "mínimo":     ("#064e3b", "#34d399"),
        "muy bajo":   ("#1e3a5f", "#60a5fa"),
        "bajo":       ("#14532d", "#86efac"),
        "bajo-medio": ("#365314", "#bef264"),
        "medio":      ("#713f12", "#fcd34d"),
        "medio-alto": ("#7c2d12", "#fb923c"),
        "alto":       ("#7f1d1d", "#f87171"),
    }

    BD = "border-bottom:1px solid rgba(99,120,180,0.10);"
    COL_W = [2.6, 1, 1.1, 1.6, 0.75, 0.75, 0.9, 0.28]

    # ── Encabezado ────────────────────────────────────────────────────────────
    header_amount = "Monto (USD / ARS)" if show_ars else "Monto (USD)"
    h_cols = st.columns(COL_W)
    HS = "color:#64748b;font-size:0.73rem;font-weight:500;padding-bottom:0.4rem;"
    for col, label in zip(h_cols, ["Activo", "Categoría", "Peso", header_amount,
                                    "Ret. esp.", "Volatilidad", "Riesgo", ""]):
        col.markdown(f"<span style='{HS}'>{label}</span>", unsafe_allow_html=True)

    st.markdown("<hr style='border:none;border-top:1px solid rgba(99,120,180,0.2);margin:0 0 0.2rem 0;'>",
                unsafe_allow_html=True)

    # ── Filas de activos ──────────────────────────────────────────────────────
    for p in positions:
        pct    = p["weight"] * 100
        amount = p["weight"] * capital
        bg, fg = tag_colors.get(p["risk_level"], ("#1a2235", "#94a3b8"))
        bar    = (f'<div style="background:rgba(99,120,180,0.12);border-radius:4px;height:4px;margin-top:3px;">'
                  f'<div style="width:{pct:.1f}%;height:4px;border-radius:4px;background:{p["color"]};"></div></div>')
        amount_html = f'<strong style="color:#eef2ff;">${amount:,.0f} USD</strong>'
        if show_ars:
            amount_html += f'<br><span style="font-size:0.7rem;color:#94a3b8;">$ {amount * exchange_rate:,.0f} ARS</span>'

        c = st.columns(COL_W)
        c[0].markdown(
            f'<div style="padding:0.35rem 0;{BD}">'
            f'<span style="display:inline-block;width:8px;height:8px;border-radius:50%;'
            f'margin-right:6px;vertical-align:middle;background:{p["color"]};"></span>'
            f'<strong style="color:#eef2ff;font-size:0.84rem;">{p["name"]}</strong>'
            f'<br><span style="font-size:0.71rem;color:#64748b;margin-left:14px;">{p["ticker"]} · {p["market"]}</span>'
            f'</div>', unsafe_allow_html=True)
        c[1].markdown(f'<div style="padding:0.35rem 0;{BD}color:#94a3b8;font-size:0.8rem;">{p["category"]}</div>',
                      unsafe_allow_html=True)
        c[2].markdown(f'<div style="padding:0.35rem 0;{BD}"><strong style="color:#eef2ff;">{pct:.1f}%</strong>{bar}</div>',
                      unsafe_allow_html=True)
        c[3].markdown(f'<div style="padding:0.35rem 0;{BD}">{amount_html}</div>', unsafe_allow_html=True)
        c[4].markdown(f'<div style="padding:0.35rem 0;{BD}color:#10d98a;">{p["expected_return"]*100:.1f}%</div>',
                      unsafe_allow_html=True)
        c[5].markdown(f'<div style="padding:0.35rem 0;{BD}color:#f0b429;">{p["volatility"]*100:.1f}%</div>',
                      unsafe_allow_html=True)
        c[6].markdown(
            f'<div style="padding:0.35rem 0;{BD}">'
            f'<span style="display:inline-block;padding:2px 8px;border-radius:6px;font-size:0.7rem;'
            f'font-weight:600;background:{bg};color:{fg};">{p["risk_level"]}</span></div>',
            unsafe_allow_html=True)
        with c[7]:
            st.markdown("<div style='padding-top:0.2rem;'>", unsafe_allow_html=True)
            if st.button("✕", key=f"rm_{p['id']}", help=f"Quitar {p['name']}"):
                current = set(st.session_state.get("excluded_assets", set()))
                st.session_state.excluded_assets = current | {p["id"]}
                st.rerun()

    # ── Fila total ────────────────────────────────────────────────────────────
    st.markdown("<hr style='border:none;border-top:2px solid rgba(99,120,180,0.25);margin:0.2rem 0;'>",
                unsafe_allow_html=True)
    total_return = portfolio["expected_cagr"] * 100
    total_vol    = portfolio["expected_volatility"] * 100
    total_cell   = f'<strong style="color:#eef2ff;">${capital:,.0f} USD</strong>'
    if show_ars:
        total_cell += f'<br><span style="font-size:0.7rem;color:#94a3b8;">$ {capital * exchange_rate:,.0f} ARS</span>'

    t = st.columns(COL_W)
    t[0].markdown("<strong style='color:#eef2ff;font-size:0.84rem;'>TOTAL CARTERA</strong>", unsafe_allow_html=True)
    t[2].markdown("<strong style='color:#eef2ff;'>100%</strong>", unsafe_allow_html=True)
    t[3].markdown(total_cell, unsafe_allow_html=True)
    t[4].markdown(f"<strong style='color:#10d98a;'>{total_return:.1f}%</strong>", unsafe_allow_html=True)
    t[5].markdown(f"<strong style='color:#f0b429;'>{total_vol:.1f}%</strong>", unsafe_allow_html=True)

    # Botón restaurar (solo si hay activos excluidos)
    excluded = st.session_state.get("excluded_assets", set())
    if excluded:
        with t[6]:
            if st.button("↩ Restaurar", key="restore_all", help="Restaurar todos los activos",
                         use_container_width=True):
                st.session_state.excluded_assets = set()
                st.rerun()

    # ── Exposición por categoría y moneda ─────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    col_cat, col_cur = st.columns(2)

    BAR_BG = "background:rgba(99,120,180,0.12);border-radius:4px;height:6px;margin-bottom:0.6rem;"

    with col_cat:
        st.markdown("**Exposición por categoría**")
        for cat, w in sorted(portfolio["category_exposure"].items(), key=lambda x: -x[1]):
            pct = w * 100
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;font-size:0.82rem;color:#94a3b8;margin-bottom:0.3rem;">'
                f'<span>{cat}</span><span style="color:#eef2ff;">{pct:.1f}%</span></div>'
                f'<div style="{BAR_BG}"><div style="width:{pct:.1f}%;height:6px;border-radius:4px;background:#4fa3ff;"></div></div>',
                unsafe_allow_html=True,
            )

    with col_cur:
        st.markdown("**Exposición por moneda**")
        cur_colors = {"USD": "#10d98a", "ARS": "#f0b429", "ARS/USD": "#60a5fa"}
        for cur, w in sorted(portfolio["currency_exposure"].items(), key=lambda x: -x[1]):
            pct = w * 100
            color = cur_colors.get(cur, "#94a3b8")
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;font-size:0.82rem;color:#94a3b8;margin-bottom:0.3rem;">'
                f'<span>{cur}</span><span style="color:#eef2ff;">{pct:.1f}%</span></div>'
                f'<div style="{BAR_BG}"><div style="width:{pct:.1f}%;height:6px;border-radius:4px;background:{color};"></div></div>',
                unsafe_allow_html=True,
            )
