import os
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="ISO Predict",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap');

    :root {
        --blue: #4f8cff;
        --blue-glow: rgba(79,140,255,0.35);
        --green: #22c55e;
        --green-glow: rgba(34,197,94,0.35);
        --gold: #facc15;
        --gold-glow: rgba(250,204,21,0.30);
        --red: #ef4444;
        --bg-primary: #06080f;
        --bg-card: rgba(255,255,255,0.035);
        --bg-card-hover: rgba(255,255,255,0.06);
        --border: rgba(255,255,255,0.08);
        --border-active: rgba(79,140,255,0.4);
        --text-primary: #f0f4ff;
        --text-secondary: #7b8bb2;
        --text-dim: #4a5578;
    }

    /* ===== GLOBAL ===== */
    .stApp {
        background: var(--bg-primary);
        background-image:
            radial-gradient(ellipse 80% 50% at 50% -20%, rgba(79,140,255,0.08), transparent),
            radial-gradient(ellipse 60% 40% at 80% 100%, rgba(34,197,94,0.04), transparent);
    }
    * { font-family: 'Inter', sans-serif !important; }
    .block-container { max-width: 960px; padding-top: 2rem !important; }

    /* ===== HEADER ===== */
    .hero { text-align: center; padding: 2.5rem 0 1.8rem; }
    .hero-icon {
        font-size: 2.8rem;
        display: block;
        margin-bottom: 0.6rem;
        filter: drop-shadow(0 0 20px rgba(79,140,255,0.4));
    }
    .hero-title {
        font-size: clamp(2rem, 6vw, 3.2rem);
        font-weight: 900;
        letter-spacing: -1px;
        color: var(--text-primary);
        margin: 0;
        line-height: 1.1;
    }
    .hero-title span {
        background: linear-gradient(135deg, var(--blue), #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub {
        font-size: clamp(0.9rem, 2.5vw, 1.1rem);
        color: var(--text-secondary);
        margin: 0.5rem 0 0;
        font-weight: 400;
    }

    /* ===== GLASS CARD ===== */
    .glass {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 24px;
        backdrop-filter: blur(20px);
        transition: border-color 0.2s, background 0.2s;
    }
    .glass:hover {
        background: var(--bg-card-hover);
        border-color: var(--border-active);
    }

    /* ===== SECTION TITLES ===== */
    .sec {
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 2.5rem 0 1rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: var(--text-primary);
    }
    .sec-dot {
        width: 8px; height: 8px;
        border-radius: 50%;
        background: var(--blue);
        box-shadow: 0 0 10px var(--blue-glow);
        flex-shrink: 0;
    }

    /* ===== TEAM SELECTOR ===== */
    .team-tag {
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: var(--text-dim);
        margin-bottom: 8px;
    }

    div[data-testid="stSelectbox"] > div > div {
        background: rgba(255,255,255,0.04) !important;
        border: 1.5px solid var(--border) !important;
        border-radius: 14px !important;
        color: var(--text-primary) !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        padding: 4px 12px !important;
        transition: border-color 0.2s !important;
    }
    div[data-testid="stSelectbox"] > div > div:hover,
    div[data-testid="stSelectbox"] > div > div:focus-within {
        border-color: var(--border-active) !important;
    }
    div[data-baseweb="select"] { background: transparent !important; }
    div[data-baseweb="popover"] { z-index: 9999 !important; }

    /* ===== VS BADGE ===== */
    .vs-center { display: flex; align-items: center; justify-content: center; padding-top: 28px; }
    .vs-pill {
        background: linear-gradient(135deg, rgba(79,140,255,0.12), rgba(167,139,250,0.12));
        border: 1px solid rgba(79,140,255,0.2);
        border-radius: 12px;
        padding: 6px 16px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
        font-weight: 700;
        color: var(--blue);
        letter-spacing: 2px;
    }

    /* ===== CHECKBOX ===== */
    div[data-testid="stCheckbox"] label p { color: var(--text-secondary) !important; font-size: 0.9rem; }

    /* ===== BUTTON ===== */
    .stButton > button {
        background: linear-gradient(135deg, var(--blue), #7c5cff) !important;
        color: white !important;
        font-weight: 800 !important;
        font-size: 1rem !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 0.8rem 1.5rem !important;
        letter-spacing: 0.3px;
        box-shadow: 0 4px 24px var(--blue-glow), inset 0 1px 0 rgba(255,255,255,0.15);
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 32px rgba(79,140,255,0.5), inset 0 1px 0 rgba(255,255,255,0.2) !important;
    }
    .stButton > button:active { transform: translateY(0) !important; }

    /* ===== PREDICTION BOX ===== */
    .pred-box {
        background: linear-gradient(135deg, rgba(79,140,255,0.06), rgba(167,139,250,0.06));
        border: 1px solid rgba(79,140,255,0.15);
        border-radius: 24px;
        padding: 2.5rem 2rem;
        text-align: center;
        margin: 1.5rem 0;
        position: relative;
        overflow: hidden;
    }
    .pred-box::before {
        content: '';
        position: absolute;
        top: -1px; left: 20%; right: 20%;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--blue), transparent);
    }
    .pred-label {
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
        color: var(--text-dim);
        margin-bottom: 8px;
    }
    .pred-result {
        font-size: clamp(1.6rem, 5vw, 2.5rem);
        font-weight: 900;
        letter-spacing: -1px;
    }
    .pred-home { background: linear-gradient(135deg, var(--blue), #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .pred-draw { background: linear-gradient(135deg, var(--gold), #f59e0b); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .pred-away { background: linear-gradient(135deg, var(--green), #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }

    /* ===== PROB BAR ===== */
    .prob-bar {
        display: flex;
        border-radius: 14px;
        overflow: hidden;
        height: 56px;
        margin: 1.2rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }
    .prob-seg {
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
        font-weight: 800;
        color: white;
        font-size: 1.1rem;
        font-family: 'JetBrains Mono', monospace;
        transition: flex 0.4s ease;
        padding: 0 4px;
        overflow: hidden;
    }
    .prob-seg small {
        font-size: 0.6rem;
        font-weight: 500;
        opacity: 0.8;
        letter-spacing: 0.5px;
        font-family: 'Inter', sans-serif;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        max-width: 90%;
    }
    .prob-home { background: var(--blue); }
    .prob-draw { background: rgba(250,204,21,0.85); color: #1a1a2e; }
    .prob-away { background: var(--green); }

    /* ===== STAT CARDS (FLEX FOR RESPONSIVENESS) ===== */
    .stat-grid { 
        display: flex; 
        flex-wrap: wrap; 
        gap: 12px; 
        margin: 1rem 0; 
    }
    .stat-card {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 16px;
        text-align: center;
        transition: border-color 0.2s;
        flex: 1 1 calc(33.333% - 12px); /* 3 colonnes par défaut */
        min-width: 140px;
    }
    .stat-card:hover { border-color: var(--border-active); }
    .stat-card .label {
        font-size: 0.65rem;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        color: var(--text-dim);
        margin-bottom: 6px;
    }
    .stat-card .value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.4rem;
        font-weight: 700;
        color: var(--text-primary);
    }
    .stat-card .sub {
        font-size: 0.72rem;
        color: var(--text-secondary);
        margin-top: 2px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    /* ===== COMPARISON TABLE ===== */
    .table-container {
        width: 100%;
        overflow-x: auto; /* Permet le scroll horizontal doux sur mobile */
        -webkit-overflow-scrolling: touch;
    }
    .cmp-table { width: 100%; border-collapse: separate; border-spacing: 0; min-width: 400px; }
    .cmp-table th {
        font-size: 0.65rem;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        color: var(--text-dim);
        padding: 12px 14px;
        text-align: center;
        border-bottom: 1px solid var(--border);
    }
    .cmp-table th:first-child { text-align: left; }
    .cmp-table td {
        padding: 12px 14px;
        font-size: 0.9rem;
        border-bottom: 1px solid rgba(255,255,255,0.04);
        text-align: center;
    }
    .cmp-table td:first-child {
        text-align: left;
        color: var(--text-secondary);
        font-size: 0.85rem;
        font-weight: 500;
    }
    .cmp-table tr:last-child td { border-bottom: none; }
    .cmp-home-val { color: var(--blue); font-weight: 700; font-family: 'JetBrains Mono', monospace; }
    .cmp-away-val { color: var(--green); font-weight: 700; font-family: 'JetBrains Mono', monospace; }
    .cmp-winner::after {
        content: '★';
        font-size: 0.6rem;
        margin-left: 4px;
        opacity: 0.6;
    }

    /* ===== MATCH ROW ===== */
    .match-row {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px 14px;
        border-radius: 12px;
        margin-bottom: 6px;
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.04);
        font-size: 0.85rem;
        transition: background 0.15s;
    }
    .match-row:hover { background: rgba(255,255,255,0.05); }
    .match-badge {
        width: 26px; height: 26px;
        border-radius: 8px;
        display: flex; align-items: center; justify-content: center;
        font-weight: 800; font-size: 0.72rem; flex-shrink: 0;
    }
    .mb-w { background: rgba(34,197,94,0.15); color: var(--green); }
    .mb-d { background: rgba(250,204,21,0.12); color: var(--gold); }
    .mb-l { background: rgba(239,68,68,0.12); color: var(--red); }
    .match-date { color: var(--text-dim); font-size: 0.78rem; flex: 1; }
    .match-score { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--text-primary); }

    /* ===== TEAM HEADER IN FORM ===== */
    .form-header {
        display: flex; align-items: center; gap: 8px;
        margin-bottom: 12px; font-weight: 700; color: var(--text-primary); font-size: 0.95rem;
    }
    .form-header .dot { width: 6px; height: 6px; border-radius: 50%; }
    .dot-home { background: var(--blue); }
    .dot-away { background: var(--green); }

    /* ===== FOOTER ===== */
    .footer { text-align: center; padding: 3rem 0 1rem; color: var(--text-dim); font-size: 0.75rem; }

    /* ===== DIVIDER ===== */
    hr { border: none !important; border-top: 1px solid var(--border) !important; margin: 1.5rem 0 !important; }

    /* ===== RESPONSIVE MEDIA QUERIES ===== */
    @media (max-width: 768px) {
        .block-container { padding: 1rem !important; max-width: 100%; }
        .hero { padding: 1.5rem 0 1rem; }
        .hero-icon { font-size: 2.2rem; }
        .glass { padding: 16px; border-radius: 16px; }
        .pred-box { padding: 1.8rem 1rem; }
        .prob-bar { height: 48px; }
        .prob-seg { font-size: 0.95rem; }
        .stat-card { flex: 1 1 calc(50% - 12px); padding: 12px; } /* 2 colonnes sur tablette */
        .stat-card .value { font-size: 1.2rem; }
        .vs-center { padding-top: 10px; padding-bottom: 10px; }
    }
    @media (max-width: 480px) {
        .hero-title { font-size: 1.8rem; }
        .hero-sub { font-size: 0.85rem; }
        .prob-bar { height: 42px; border-radius: 10px; }
        .prob-seg { font-size: 0.85rem; }
        .stat-card { flex: 1 1 100%; } /* 1 seule colonne pleine largeur sur petit mobile */
        .cmp-table th, .cmp-table td { padding: 10px 8px; font-size: 0.8rem; }
    }

    /* ===== STREAMLIT OVERRIDES ===== */
    [data-testid="stMetric"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: 14px !important;
        padding: 14px !important;
    }
    [data-testid="stMetricValue"] { font-family: 'JetBrains Mono', monospace !important; font-size: 1.3rem !important; }
    [data-testid="stMetricLabel"] { font-size: 0.75rem !important; letter-spacing: 0.5px; }

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


def api_get(endpoint):
    try:
        resp = requests.get(f"{API_URL}{endpoint}", timeout=15)
        resp.raise_for_status()
        return resp.json()
    except requests.ConnectionError:
        st.error("Backend non disponible. Réessayez plus tard.")
        st.stop()
    except Exception as e:
        st.error(f"Erreur API : {e}")
        st.stop()


def api_post(endpoint, data):
    try:
        resp = requests.post(f"{API_URL}{endpoint}", json=data, timeout=15)
        resp.raise_for_status()
        return resp.json()
    except requests.ConnectionError:
        st.error("Backend non disponible. Réessayez plus tard.")
        st.stop()
    except requests.HTTPError as e:
        detail = e.response.json().get("detail", str(e)) if e.response else str(e)
        st.error(f"Erreur : {detail}")
        st.stop()


# ═══════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════
st.markdown("""
<div class="hero">
    <span class="hero-icon">⚽</span>
    <p class="hero-title"><span>ISO</span> Predict</p>
    <p class="hero-sub">Prédiction de résultats de matches internationaux</p>
</div>
""", unsafe_allow_html=True)

data = api_get("/teams")
teams = data["teams"]

# ═══════════════════════════════════════════════════
# MATCH SETUP
# ═══════════════════════════════════════════════════
st.markdown('<div class="glass">', unsafe_allow_html=True)

c1, c_vs, c2 = st.columns([5, 1, 5])

with c1:
    st.markdown('<div class="team-tag">🏠 Domicile</div>', unsafe_allow_html=True)
    home_team = st.selectbox(
        "Domicile", teams,
        index=teams.index("France") if "France" in teams else 0,
        key="home", label_visibility="collapsed",
    )

with c_vs:
    st.markdown('<div class="vs-center"><span class="vs-pill">VS</span></div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="team-tag">✈️ Extérieur</div>', unsafe_allow_html=True)
    away_team = st.selectbox(
        "Extérieur", teams,
        index=teams.index("Brazil") if "Brazil" in teams else 1,
        key="away", label_visibility="collapsed",
    )

st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
neutral = st.checkbox("🏟️ Terrain neutre")
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_, btn_c, _ = st.columns([1, 2, 1])
with btn_c:
    predict = st.button("🔮  Prédire le résultat", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════
# RESULTS
# ═══════════════════════════════════════════════════
if predict:
    result = api_post("/predict", {
        "home_team": home_team,
        "away_team": away_team,
        "neutral": neutral,
    })

    prob = result["probabilities"]
    p_home = prob.get("Domicile", 0)
    p_draw = prob.get("Nul", 0)
    p_away = prob.get("Extérieur", 0)

    pred = result["prediction"]
    pred_cls = "pred-home" if "Domicile" in pred else ("pred-draw" if "Nul" in pred else "pred-away")

    st.markdown(f"""
    <div class="pred-box">
        <p class="pred-label">Résultat prédit</p>
        <p class="pred-result {pred_cls}">{pred}</p>
    </div>
    """, unsafe_allow_html=True)

    # Probability bar
    st.markdown(f"""
    <div class="prob-bar">
        <div class="prob-seg prob-home" style="flex:{p_home}">
            {p_home}%
            <small>{home_team}</small>
        </div>
        <div class="prob-seg prob-draw" style="flex:{p_draw}">
            {p_draw}%
            <small>Nul</small>
        </div>
        <div class="prob-seg prob-away" style="flex:{p_away}">
            {p_away}%
            <small>{away_team}</small>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stat cards
    home_stats = api_get(f"/team_stats/{home_team}")
    away_stats = api_get(f"/team_stats/{away_team}")

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="label">Classement</div>
            <div class="value">{home_stats['rank'] or '—'}</div>
            <div class="sub">🏠 {home_team}</div>
        </div>
        <div class="stat-card">
            <div class="label">Points</div>
            <div class="value">{home_stats['total_points'] or '—'}</div>
            <div class="sub">🏠 {home_team}</div>
        </div>
        <div class="stat-card">
            <div class="label">Forme</div>
            <div class="value">{home_stats['avg_outcome'] or '—'}</div>
            <div class="sub">🏠 {home_team}</div>
        </div>
        <div class="stat-card">
            <div class="label">Classement</div>
            <div class="value">{away_stats['rank'] or '—'}</div>
            <div class="sub">✈️ {away_team}</div>
        </div>
        <div class="stat-card">
            <div class="label">Points</div>
            <div class="value">{away_stats['total_points'] or '—'}</div>
            <div class="sub">✈️ {away_team}</div>
        </div>
        <div class="stat-card">
            <div class="label">Forme</div>
            <div class="value">{away_stats['avg_outcome'] or '—'}</div>
            <div class="sub">✈️ {away_team}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ─── COMPARISON TABLE ───
    st.markdown('<div class="sec"><span class="sec-dot"></span> Comparaison directe</div>', unsafe_allow_html=True)

    def cmp_val(a, b):
        try:
            return float(a) > float(b)
        except (TypeError, ValueError):
            return False

    rows = [
        ("Classement FIFA", home_stats['rank'] or 'N/A', away_stats['rank'] or 'N/A',
         cmp_val(away_stats['rank'], home_stats['rank'])),
        ("Points FIFA", home_stats['total_points'] or 'N/A', away_stats['total_points'] or 'N/A',
         cmp_val(home_stats['total_points'], away_stats['total_points'])),
        ("Buts marqués (moy.)", home_stats['avg_goals_scored'], away_stats['avg_goals_scored'],
         cmp_val(home_stats['avg_goals_scored'], away_stats['avg_goals_scored'])),
        ("Buts encaissés (moy.)", home_stats['avg_goals_conceded'], away_stats['avg_goals_conceded'],
         cmp_val(away_stats['avg_goals_conceded'], home_stats['avg_goals_conceded'])),
        ("Diff. de buts", home_stats['avg_goal_diff'], away_stats['avg_goal_diff'],
         cmp_val(home_stats['avg_goal_diff'], away_stats['avg_goal_diff'])),
        ("Forme récente", home_stats['avg_outcome'], away_stats['avg_outcome'],
         cmp_val(home_stats['avg_outcome'], away_stats['avg_outcome'])),
    ]

    table_html = '<div class="glass" style="padding:0;overflow:hidden"><div class="table-container"><table class="cmp-table">'
    table_html += f'<tr><th></th><th>🏠 {home_team}</th><th>✈️ {away_team}</th></tr>'
    for label, hv, av, h_wins in rows:
        hc = " cmp-home-val cmp-winner" if h_wins else " cmp-home-val"
        ac = " cmp-away-val cmp-winner" if not h_wins else " cmp-away-val"
        table_html += f'<tr><td>{label}</td><td class="{hc}">{hv}</td><td class="{ac}">{av}</td></tr>'
    table_html += '</table></div></div>'
    st.markdown(table_html, unsafe_allow_html=True)

    # ─── RADAR ───
    st.markdown('<div class="sec"><span class="sec-dot"></span> Profil comparatif</div>', unsafe_allow_html=True)

    categories = ["Attaque", "Défense", "Forme", "Classement", "Points"]

    def norm(val, mx):
        return min(val / mx * 10, 10) if mx else 0

    mx_s = max(home_stats["avg_goals_scored"], away_stats["avg_goals_scored"], 1)
    mx_c = max(home_stats["avg_goals_conceded"], away_stats["avg_goals_conceded"], 1)
    mx_r = max(home_stats["rank"] or 100, away_stats["rank"] or 100, 1)
    mx_p = max(home_stats["total_points"] or 1, away_stats["total_points"] or 1, 1)

    h_radar = [
        norm(home_stats["avg_goals_scored"], mx_s),
        10 - norm(home_stats["avg_goals_conceded"], mx_c),
        norm(home_stats["avg_outcome"] + 1, 2),
        10 - norm(home_stats["rank"] or 100, mx_r),
        norm(home_stats["total_points"] or 0, mx_p),
    ]
    a_radar = [
        norm(away_stats["avg_goals_scored"], mx_s),
        10 - norm(away_stats["avg_goals_conceded"], mx_c),
        norm(away_stats["avg_outcome"] + 1, 2),
        10 - norm(away_stats["rank"] or 100, mx_r),
        norm(away_stats["total_points"] or 0, mx_p),
    ]

    fig_r = go.Figure()
    fig_r.add_trace(go.Scatterpolar(
        r=h_radar + [h_radar[0]], theta=categories + [categories[0]],
        fill="toself", name=home_team,
        line=dict(color="#4f8cff", width=2),
        fillcolor="rgba(79,140,255,0.15)",
    ))
    fig_r.add_trace(go.Scatterpolar(
        r=a_radar + [a_radar[0]], theta=categories + [categories[0]],
        fill="toself", name=away_team,
        line=dict(color="#22c55e", width=2),
        fillcolor="rgba(34,197,94,0.15)",
    ))
    fig_r.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 10], gridcolor="rgba(255,255,255,0.06)", tickfont=dict(color="#4a5578", size=9)),
            angularaxis=dict(gridcolor="rgba(255,255,255,0.06)", tickfont=dict(color="#7b8bb2", size=11)),
        ),
        showlegend=True,
        legend=dict(font=dict(color="#f0f4ff", size=12), x=0.5, xanchor="center", y=-0.15, orientation="h"),
        paper_bgcolor="rgba(0,0,0,0)",
        height=400,
        margin=dict(l=40, r=40, t=30, b=50),
    )
    st.markdown('<div class="glass" style="padding:8px">', unsafe_allow_html=True)
    st.plotly_chart(fig_r, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    # ─── RECENT FORM ───
    st.markdown('<div class="sec"><span class="sec-dot"></span> Forme récente</div>', unsafe_allow_html=True)

    h_matches = home_stats.get("recent_matches", [])[-5:]
    a_matches = away_stats.get("recent_matches", [])[-5:]

    def render_matches(team_name, matches, dot_cls):
        html = f'<div class="glass" style="padding:16px"><div class="form-header"><span class="dot {dot_cls}"></span>{team_name}</div>'
        for m in matches:
            badge_cls = f"mb-{m['outcome'].lower()}"
            html += f'''
            <div class="match-row">
                <span class="match-badge {badge_cls}">{m['outcome']}</span>
                <span class="match-date">{m['date']}</span>
                <span class="match-score">{m['goals_for']:.0f} – {m['goals_against']:.0f}</span>
            </div>'''
        html += '</div>'
        return html

    mc1, mc2 = st.columns(2)
    with mc1:
        st.markdown(render_matches(home_team, h_matches, "dot-home"), unsafe_allow_html=True)
    with mc2:
        st.markdown(render_matches(away_team, a_matches, "dot-away"), unsafe_allow_html=True)

    # ─── GOALS EVOLUTION ───
    st.markdown('<div class="sec"><span class="sec-dot"></span> Évolution des buts</div>', unsafe_allow_html=True)

    h_goals = [m.get("goals_for", 0) for m in home_stats.get("recent_matches", [])[-10:]]
    a_goals = [m.get("goals_for", 0) for m in away_stats.get("recent_matches", [])[-10:]]

    fig_g = go.Figure()
    fig_g.add_trace(go.Scatter(
        y=h_goals, mode="lines+markers", name=home_team,
        line=dict(color="#4f8cff", width=3, shape="spline"),
        marker=dict(size=8, line=dict(color="#4f8cff", width=2)),
        fill="tozeroy", fillcolor="rgba(79,140,255,0.06)",
    ))
    fig_g.add_trace(go.Scatter(
        y=a_goals, mode="lines+markers", name=away_team,
        line=dict(color="#22c55e", width=3, shape="spline"),
        marker=dict(size=8, line=dict(color="#22c55e", width=2)),
        fill="tozeroy", fillcolor="rgba(34,197,94,0.06)",
    ))
    fig_g.update_layout(
        height=280,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="rgba(255,255,255,0.04)", showgrid=False, zeroline=False),
        yaxis=dict(gridcolor="rgba(255,255,255,0.04)", zeroline=False, title=dict(text="Buts", font=dict(color="#4a5578", size=11))),
        legend=dict(font=dict(color="#f0f4ff", size=11), orientation="h", y=1.12, x=0.5, xanchor="center"),
        margin=dict(l=10, r=10, t=10, b=10),
    )
    st.markdown('<div class="glass" style="padding:8px">', unsafe_allow_html=True)
    st.plotly_chart(fig_g, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════
st.markdown("""
<div class="footer">
    <p>ISO Predict · Prédiction de matches internationaux</p>
</div>
""", unsafe_allow_html=True)