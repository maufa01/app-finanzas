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


def render_pie_chart(portfolio: dict):
    """Gráfico de torta donut con distribución de cartera."""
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

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def render_evolution_chart(simulation: dict, initial_capital: float, years: int):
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

    # ── Estadísticas MC ───────────────────────────────────────────────────────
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


def render_allocation_table(portfolio: dict, capital: float):
    """Tabla detallada de asignación de activos."""
    positions = portfolio["positions"]

    tag_bg = {
        "mínimo":     ("#064e3b", "#34d399"),
        "muy bajo":   ("#1e3a5f", "#60a5fa"),
        "bajo":       ("#14532d", "#86efac"),
        "bajo-medio": ("#365314", "#bef264"),
        "medio":      ("#713f12", "#fcd34d"),
        "medio-alto": ("#7c2d12", "#fb923c"),
        "alto":       ("#7f1d1d", "#f87171"),
    }

    rows_html = ""
    for p in positions:
        pct      = p["weight"] * 100
        amount   = p["weight"] * capital
        ret_pct  = p["expected_return"] * 100
        vol_pct  = p["volatility"] * 100
        risk     = p["risk_level"]
        bg, fg   = tag_bg.get(risk, ("#1a2235", "#94a3b8"))

        bar = f"""
        <div class="pct-bar-bg">
            <div class="pct-bar-fill" style="width:{pct}%;background:{p['color']};"></div>
        </div>
        """
        rows_html += f"""
        <tr>
            <td>
                <span class="asset-dot" style="background:{p['color']};"></span>
                <strong style="color:#eef2ff;">{p['name']}</strong><br>
                <span style="font-size:0.75rem;color:#64748b;">{p['ticker']} · {p['market']}</span>
            </td>
            <td>
                <span style="font-size:0.75rem;color:#94a3b8;">{p['category']}</span>
            </td>
            <td>
                <strong style="color:#eef2ff;">{pct:.1f}%</strong><br>{bar}
            </td>
            <td style="color:#eef2ff;font-weight:600;">${amount:,.0f}</td>
            <td style="color:#10d98a;">{ret_pct:.1f}%</td>
            <td style="color:#f0b429;">{vol_pct:.1f}%</td>
            <td>
                <span class="tag" style="background:{bg};color:{fg};">{risk}</span>
            </td>
        </tr>
        """

    # Total row
    total_return = portfolio["expected_cagr"] * 100
    total_vol    = portfolio["expected_volatility"] * 100

    table_html = f"""
    <div style="overflow-x:auto;background:var(--bg-card);border:1px solid var(--border);border-radius:14px;padding:0.5rem;">
    <table class="alloc-table">
        <thead>
            <tr>
                <th>Activo</th>
                <th>Categoría</th>
                <th>Peso</th>
                <th>Monto (USD)</th>
                <th>Ret. esperado</th>
                <th>Volatilidad</th>
                <th>Riesgo</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
            <tr style="border-top:2px solid var(--border);">
                <td colspan="2"><strong style="color:#eef2ff;">TOTAL CARTERA</strong></td>
                <td><strong style="color:#eef2ff;">100%</strong></td>
                <td><strong style="color:#eef2ff;">${capital:,.0f}</strong></td>
                <td><strong style="color:#10d98a;">{total_return:.1f}%</strong></td>
                <td><strong style="color:#f0b429;">{total_vol:.1f}%</strong></td>
                <td></td>
            </tr>
        </tbody>
    </table>
    </div>
    """
    st.markdown(table_html, unsafe_allow_html=True)

    # ── Exposición por categoría ───────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    col_cat, col_cur = st.columns(2)

    with col_cat:
        st.markdown("**Exposición por categoría**")
        cat_exp = portfolio["category_exposure"]
        for cat, w in sorted(cat_exp.items(), key=lambda x: -x[1]):
            pct = w * 100
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;'
                f'font-size:0.82rem;color:#94a3b8;margin-bottom:0.3rem;">'
                f'<span>{cat}</span><span style="color:#eef2ff;">{pct:.1f}%</span></div>'
                f'<div class="pct-bar-bg" style="margin-bottom:0.6rem;">'
                f'<div class="pct-bar-fill" style="width:{pct}%;background:#4fa3ff;"></div></div>',
                unsafe_allow_html=True,
            )

    with col_cur:
        st.markdown("**Exposición por moneda**")
        cur_exp = portfolio["currency_exposure"]
        cur_colors = {"USD": "#10d98a", "ARS": "#f0b429", "ARS/USD": "#60a5fa"}
        for cur, w in sorted(cur_exp.items(), key=lambda x: -x[1]):
            pct = w * 100
            col = cur_colors.get(cur, "#94a3b8")
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;'
                f'font-size:0.82rem;color:#94a3b8;margin-bottom:0.3rem;">'
                f'<span>{cur}</span><span style="color:#eef2ff;">{pct:.1f}%</span></div>'
                f'<div class="pct-bar-bg" style="margin-bottom:0.6rem;">'
                f'<div class="pct-bar-fill" style="width:{pct}%;background:{col};"></div></div>',
                unsafe_allow_html=True,
            )
