import os
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="FIFA Match Predictor",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a2e 50%, #16213e 100%);
    }

    * { font-family: 'Inter', sans-serif !important; }

    .main-title {
        text-align: center;
        font-size: 2.8rem;
        font-weight: 900;
        background: linear-gradient(120deg, #00d2ff, #3a7bd5, #00d2ff);
        background-size: 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        padding-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #8892b0;
        font-size: 1.1rem;
        margin-top: 0;
        padding-top: 0;
    }

    .team-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        backdrop-filter: blur(10px);
        transition: transform 0.2s;
    }

    .team-card:hover { transform: translateY(-2px); }

    .team-name {
        font-size: 1.4rem;
        font-weight: 700;
        color: #ccd6f6;
    }

    .stat-value {
        font-size: 2rem;
        font-weight: 900;
        color: #00d2ff;
    }

    .stat-label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #8892b0;
    }

    .prediction-box {
        background: linear-gradient(135deg, rgba(0,210,255,0.15), rgba(58,123,213,0.15));
        border: 2px solid rgba(0,210,255,0.3);
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        margin: 20px 0;
    }

    .prediction-result {
        font-size: 2rem;
        font-weight: 900;
        background: linear-gradient(120deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .vs-badge {
        font-size: 3rem;
        font-weight: 900;
        color: #3a7bd5;
        text-shadow: 0 0 30px rgba(58,123,213,0.5);
    }

    div[data-testid="stSelectbox"] > div > div {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 12px !important;
        color: #ccd6f6 !important;
    }

    div[data-baseweb="select"] {
        background: transparent !important;
    }

    section[data-testid="stSidebar"] {
        background: #0a0a1a !important;
    }

    .stMetric > div {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 12px;
        padding: 16px;
    }

    .match-result-row {
        display: flex;
        align-items: center;
        padding: 6px 12px;
        border-radius: 8px;
        margin-bottom: 4px;
        font-size: 0.85rem;
    }

    .result-W { background: rgba(0,210,100,0.15); color: #00d264; }
    .result-D { background: rgba(255,200,0,0.15); color: #ffc800; }
    .result-L { background: rgba(255,50,50,0.15); color: #ff3232; }
</style>
""", unsafe_allow_html=True)


def api_get(endpoint):
    try:
        resp = requests.get(f"{API_URL}{endpoint}", timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.ConnectionError:
        st.error("Backend non démarré. Lancez : `uvicorn app.api:app --reload`")
        st.stop()
    except Exception as e:
        st.error(f"Erreur API : {e}")
        st.stop()


def api_post(endpoint, data):
    try:
        resp = requests.post(f"{API_URL}{endpoint}", json=data, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.ConnectionError:
        st.error("Backend non démarré. Lancez : `uvicorn app.api:app --reload`")
        st.stop()
    except requests.HTTPError as e:
        detail = e.response.json().get("detail", str(e)) if e.response else str(e)
        st.error(f"Erreur : {detail}")
        st.stop()


st.markdown('<p class="main-title">⚽ FIFA Match Predictor</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Prédiction de résultats de matches internationaux basée sur le Machine Learning</p>', unsafe_allow_html=True)
st.markdown("")

data = api_get("/teams")
teams = data["teams"]

col1, vs_col, col2 = st.columns([5, 1, 5])

with col1:
    st.markdown("#### 🏠 Équipe Domicile")
    home_team = st.selectbox("Sélectionnez l'équipe à domicile", teams, index=teams.index("France") if "France" in teams else 0, key="home")

with col2:
    st.markdown("#### ✈️ Équipe Extérieur")
    away_team = st.selectbox("Sélectionnez l'équipe extérieur", teams, index=teams.index("Brazil") if "Brazil" in teams else 1, key="away")

with vs_col:
    st.markdown("")
    st.markdown("")
    st.markdown('<p class="vs-badge">VS</p>', unsafe_allow_html=True)

neutral = st.checkbox("🏟️ Terrain neutre", value=False)

st.markdown("")

btn_col1, btn_col2, btn_col3 = st.columns([1, 2, 1])
with btn_col2:
    predict_btn = st.button("🔮 Prédire le résultat", type="primary", use_container_width=True)

st.markdown("---")

if predict_btn:
    result = api_post("/predict", {
        "home_team": home_team,
        "away_team": away_team,
        "neutral": neutral,
    })

    st.markdown(f"""
    <div class="prediction-box">
        <p class="prediction-result">{result['prediction']}</p>
    </div>
    """, unsafe_allow_html=True)

    prob = result["probabilities"]
    prob_home = prob.get("Domicile", 0)
    prob_draw = prob.get("Nul", 0)
    prob_away = prob.get("Extérieur", 0)

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=[prob_home], y=[""],
        orientation="h",
        name=f"{home_team} ({prob_home}%)",
        marker=dict(color="#3a7bd5", line=dict(width=0)),
        text=[f"{prob_home}%"],
        textposition="inside",
        textfont=dict(color="white", size=16, family="Inter"),
    ))
    fig.add_trace(go.Bar(
        x=[prob_draw], y=[""],
        orientation="h",
        name=f"Nul ({prob_draw}%)",
        marker=dict(color="#ffc800", line=dict(width=0)),
        text=[f"{prob_draw}%"],
        textposition="inside",
        textfont=dict(color="white", size=16, family="Inter"),
    ))
    fig.add_trace(go.Bar(
        x=[prob_away], y=[""],
        orientation="h",
        name=f"{away_team} ({prob_away}%)",
        marker=dict(color="#00d264", line=dict(width=0)),
        text=[f"{prob_away}%"],
        textposition="inside",
        textfont=dict(color="white", size=16, family="Inter"),
    ))

    fig.update_layout(
        barmode="stack",
        height=80,
        margin=dict(l=0, r=0, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.05,
            xanchor="center",
            x=0.5,
            font=dict(color="#ccd6f6", size=13),
        ),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
    )

    st.plotly_chart(fig, use_container_width=True)

    p_col1, p_col2, p_col3 = st.columns(3)
    with p_col1:
        st.metric(label=f"🏠 {home_team}", value=f"{prob_home}%", delta="Domicile")
    with p_col2:
        st.metric(label="⚖️ Nul", value=f"{prob_draw}%")
    with p_col3:
        st.metric(label=f"✈️ {away_team}", value=f"{prob_away}%", delta="Extérieur")

    st.markdown("---")

    st.markdown("### 📊 Comparaison des équipes")

    home_stats = api_get(f"/team_stats/{home_team}")
    away_stats = api_get(f"/team_stats/{away_team}")

    cmp_col1, cmp_col2, cmp_col3 = st.columns(3)

    with cmp_col1:
        st.markdown(f"**FIFA Rank**")
        st.markdown(f"🏠 {home_stats['rank'] or 'N/A'}")
        st.markdown(f"✈️ {away_stats['rank'] or 'N/A'}")

    with cmp_col2:
        st.markdown(f"**Points FIFA**")
        st.markdown(f"🏠 {home_stats['total_points'] or 'N/A'}")
        st.markdown(f"✈️ {away_stats['total_points'] or 'N/A'}")

    with cmp_col3:
        st.markdown(f"**Buts marqués (moy.)**")
        st.markdown(f"🏠 {home_stats['avg_goals_scored']}")
        st.markdown(f"✈️ {away_stats['avg_goals_scored']}")

    cmp_col4, cmp_col5, cmp_col6 = st.columns(3)

    with cmp_col4:
        st.markdown(f"**Buts encaissés (moy.)**")
        st.markdown(f"🏠 {home_stats['avg_goals_conceded']}")
        st.markdown(f"✈️ {away_stats['avg_goals_conceded']}")

    with cmp_col5:
        st.markdown(f"**Diff. de buts (moy.)**")
        st.markdown(f"🏠 {home_stats['avg_goal_diff']}")
        st.markdown(f"✈️ {away_stats['avg_goal_diff']}")

    with cmp_col6:
        st.markdown(f"**Forme récente**")
        home_form = home_stats['avg_outcome']
        away_form = away_stats['avg_outcome']
        st.markdown(f"🏠 {home_form}")
        st.markdown(f"✈️ {away_form}")

    st.markdown("---")

    radar_col1, radar_col2 = st.columns(2)

    categories = ["Buts marqués", "Défense", "Forme", "Classement FIFA", "Points FIFA"]

    def normalize(val, max_val):
        if max_val == 0:
            return 0
        return min(val / max_val * 10, 10)

    h_max_scored = max(home_stats["avg_goals_scored"], away_stats["avg_goals_scored"], 1)
    h_max_conceded = max(home_stats["avg_goals_conceded"], away_stats["avg_goals_conceded"], 1)
    h_max_form = max(abs(home_stats["avg_outcome"]), abs(away_stats["avg_outcome"]), 0.1)
    h_max_rank = max(home_stats["rank"] or 100, away_stats["rank"] or 100, 1)
    h_max_points = max(home_stats["total_points"] or 1, away_stats["total_points"] or 1, 1)

    home_radar = [
        normalize(home_stats["avg_goals_scored"], h_max_scored),
        10 - normalize(home_stats["avg_goals_conceded"], h_max_conceded),
        normalize(home_stats["avg_outcome"] + 1, 2),
        10 - normalize(home_stats["rank"] or 100, h_max_rank),
        normalize(home_stats["total_points"] or 0, h_max_points),
    ]

    away_radar = [
        normalize(away_stats["avg_goals_scored"], h_max_scored),
        10 - normalize(away_stats["avg_goals_conceded"], h_max_conceded),
        normalize(away_stats["avg_outcome"] + 1, 2),
        10 - normalize(away_stats["rank"] or 100, h_max_rank),
        normalize(away_stats["total_points"] or 0, h_max_points),
    ]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=home_radar + [home_radar[0]],
        theta=categories + [categories[0]],
        fill="toself",
        name=home_team,
        line=dict(color="#3a7bd5"),
        fillcolor="rgba(58,123,213,0.2)",
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=away_radar + [away_radar[0]],
        theta=categories + [categories[0]],
        fill="toself",
        name=away_team,
        line=dict(color="#00d264"),
        fillcolor="rgba(0,210,100,0.2)",
    ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 10], gridcolor="rgba(255,255,255,0.1)"),
            angularaxis=dict(gridcolor="rgba(255,255,255,0.1)", tickfont=dict(color="#8892b0")),
        ),
        showlegend=True,
        legend=dict(font=dict(color="#ccd6f6"), x=0.5, xanchor="center", y=-0.1, orientation="h"),
        paper_bgcolor="rgba(0,0,0,0)",
        height=450,
        margin=dict(l=60, r=60, t=40, b=40),
    )

    st.plotly_chart(fig_radar, use_container_width=True)

    hist_col1, hist_col2 = st.columns(2)

    with hist_col1:
        st.markdown(f"#### 🏠 Forme récente - {home_team}")
        home_matches = home_stats.get("recent_matches", [])
        for m in home_matches[-5:]:
            result_class = f"result-{m['outcome']}"
            st.markdown(
                f'<div class="match-result-row {result_class}">'
                f'<strong>{m["outcome"]}</strong>&nbsp;&nbsp;'
                f'{m["date"]}&nbsp;&nbsp;'
                f'{m["goals_for"]:.0f} - {m["goals_against"]:.0f}'
                f'</div>',
                unsafe_allow_html=True,
            )

    with hist_col2:
        st.markdown(f"#### ✈️ Forme récente - {away_team}")
        away_matches = away_stats.get("recent_matches", [])
        for m in away_matches[-5:]:
            result_class = f"result-{m['outcome']}"
            st.markdown(
                f'<div class="match-result-row {result_class}">'
                f'<strong>{m["outcome"]}</strong>&nbsp;&nbsp;'
                f'{m["date"]}&nbsp;&nbsp;'
                f'{m["goals_for"]:.0f} - {m["goals_against"]:.0f}'
                f'</div>',
                unsafe_allow_html=True,
            )

    fig_form = go.Figure()

    home_form_values = [m.get("goals_for", 0) for m in home_stats.get("recent_matches", [])[-10:]]
    away_form_values = [m.get("goals_for", 0) for m in away_stats.get("recent_matches", [])[-10:]]

    fig_form.add_trace(go.Scatter(
        y=home_form_values, mode="lines+markers", name=home_team,
        line=dict(color="#3a7bd5", width=3), marker=dict(size=8),
    ))
    fig_form.add_trace(go.Scatter(
        y=away_form_values, mode="lines+markers", name=away_team,
        line=dict(color="#00d264", width=3), marker=dict(size=8),
    ))
    fig_form.update_layout(
        title="Évolution des buts marqués (10 derniers matchs)",
        height=300,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="Match", gridcolor="rgba(255,255,255,0.05)"),
        yaxis=dict(title="Buts", gridcolor="rgba(255,255,255,0.05)"),
        legend=dict(font=dict(color="#ccd6f6"), orientation="h", y=1.1, x=0.5, xanchor="center"),
        margin=dict(l=0, r=0, t=40, b=0),
    )

    st.plotly_chart(fig_form, use_container_width=True)
