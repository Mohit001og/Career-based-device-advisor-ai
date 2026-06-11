"""About Page — Career Device Advisor AI"""
import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

if "language" not in st.session_state:
    st.session_state["language"] = "English"

from utils.translations import t

st.set_page_config(page_title="About | Device Advisor AI", page_icon="ℹ️",
                   layout="wide", initial_sidebar_state="expanded",
                   menu_items={"Get Help":None,"Report a bug":None,"About":None})

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
* { font-family:'Inter',-apple-system,sans-serif !important; box-sizing:border-box; letter-spacing:0 !important; }
.material-icons,.material-symbols-outlined,.material-symbols-rounded,.material-symbols-sharp { font-family:'Material Symbols Rounded','Material Symbols Outlined','Material Icons' !important; font-weight:normal !important; font-style:normal !important; letter-spacing:normal !important; text-transform:none !important; }
[data-testid="stDeployButton"],[data-testid="stToolbar"],#MainMenu,footer { display:none !important; visibility:hidden !important; }
[data-testid="stHeader"] { background:transparent !important; }
.stApp { background:#F8FAFC; min-height:100vh; color:#1E293B !important; }
.main .block-container { background:transparent; padding:1.5rem 2.5rem 3rem; }
[data-testid="stSidebar"] { background:#0F172A !important; border-right:none; box-shadow:4px 0 24px rgba(15,23,42,0.15); min-width:19rem !important; width:19rem !important; visibility:visible !important; opacity:1 !important; transform:translateX(0) !important; z-index:999 !important; }
[data-testid="stSidebarCollapseButton"] { display:none !important; }
[data-testid="stSidebar"] * { color:#F0F9FF !important; }
[data-testid="stSidebar"] strong { color:#fff !important; }
[data-testid="stSidebar"] [data-testid="stPageLink"] a,
[data-testid="stSidebar"] [data-testid="stPageLink"] p,
[data-testid="stSidebar"] [data-testid="stPageLink"] span { color:#CBD5E1 !important; -webkit-text-fill-color:#CBD5E1 !important; font-size:0.95rem !important; font-weight:600 !important; transition:all 0.2s !important; }
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover a,
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover p,
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover span { color:#ffffff !important; -webkit-text-fill-color:#ffffff !important; }
.stApp p, .stApp li, .stApp span { color:#475569; }
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp h6 { color:#0F172A !important; font-weight:800 !important; letter-spacing:-0.02em !important; }
.stApp strong { color:#0F172A !important; font-weight:700 !important; }
.stButton button { background:#2563EB !important; color:#fff !important; border:none !important; border-radius:10px !important; font-weight:700 !important; box-shadow:0 4px 18px rgba(37,99,235,0.25) !important; transition:all 0.25s !important; }
.stButton button *, .stButton button p, .stButton button span, .stButton button div { color:#fff !important; -webkit-text-fill-color:#fff !important; font-weight:700 !important; }
.stButton button:hover { background:#1D4ED8 !important; transform:translateY(-2px) !important; }
::-webkit-scrollbar { width:5px; } ::-webkit-scrollbar-track { background:#EFF6FF; }
::-webkit-scrollbar-thumb { background:#93C5FD; border-radius:4px; }

.page-banner { background:linear-gradient(135deg,#0F172A 0%,#1E293B 100%); border-radius:16px; padding:1.75rem 2.5rem; margin-bottom:2rem; box-shadow:0 10px 30px rgba(15,23,42,0.15); }
.pb-label { font-size:0.68rem !important; font-weight:700 !important; color:rgba(255,255,255,0.6) !important; text-transform:uppercase; letter-spacing:0.18em; margin-bottom:0.4rem; }
.pb-title { font-size:1.7rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.03em; }
.pb-sub { font-size:0.88rem !important; color:rgba(255,255,255,0.7) !important; margin-top:0.3rem; }
.sec-eyebrow { font-size:0.68rem !important; font-weight:700 !important; letter-spacing:0.2em; text-transform:uppercase; color:#2563EB !important; display:flex; align-items:center; gap:0.5rem; margin-bottom:0.4rem; }
.sec-eyebrow::before { content:''; display:inline-block; width:18px; height:2px; background:#2563EB; border-radius:2px; }
.sec-heading { font-size:1.3rem !important; font-weight:800 !important; color:#0F172A !important; margin:0 0 1.25rem !important; letter-spacing:-0.02em; }
.info-card { background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:1.5rem; box-shadow:0 2px 8px rgba(15,23,42,0.04); transition:all 0.2s; animation:fadeUp 0.45s ease both; }
.info-card:hover { box-shadow:0 8px 24px rgba(15,23,42,0.08); border-color:#CBD5E1; transform:translateY(-2px); }
.tech-pill { display:inline-flex; align-items:center; gap:0.5rem; background:#F8FAFC; border:1px solid #E2E8F0; border-radius:8px; padding:0.5rem 1rem; margin:0.3rem; font-size:0.84rem !important; color:#0F172A !important; font-weight:600 !important; transition:all 0.2s; }
.tech-pill:hover { background:#F1F5F9; border-color:#CBD5E1; transform:translateY(-1px); }
.team-card { background:#0F172A; border-radius:14px; padding:1.5rem; text-align:center; transition:all 0.25s; animation:fadeUp 0.5s ease both; }
.team-card:hover { box-shadow:0 10px 32px rgba(15,23,42,0.2); transform:translateY(-4px); }
.stApp .team-card *, .stApp .team-card div, .stApp .team-card span { color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 700 !important; }
.stApp .team-card .tc-role { color: rgba(255,255,255,0.7) !important; -webkit-text-fill-color: rgba(255,255,255,0.7) !important; font-weight: 600 !important; }
.stApp .team-card .tc-tasks { color: rgba(255,255,255,0.85) !important; -webkit-text-fill-color: rgba(255,255,255,0.85) !important; font-weight: 500 !important; }
.tc-avatar { font-size:2.5rem; margin-bottom:0.5rem; display:block; }
.tc-name { font-size:0.95rem !important; font-weight:800 !important; color:#fff !important; margin-bottom:0.2rem; }
.tc-role { font-size:0.72rem !important; color:rgba(255,255,255,0.65) !important; font-weight:600 !important; text-transform:uppercase; letter-spacing:0.08em; }
.tc-tasks { font-size:0.78rem !important; color:rgba(255,255,255,0.75) !important; margin-top:0.5rem; line-height:1.5; }
.problem-card { background:#fff; border:1px solid #E2E8F0; border-left:4px solid #2563EB; border-radius:0 14px 14px 0; padding:1.5rem 1.75rem; box-shadow:0 2px 8px rgba(15,23,42,0.04); animation:fadeUp 0.45s ease both; }
.feature-row { display:flex; align-items:flex-start; gap:0.75rem; padding:0.65rem 0.5rem; border-bottom:1px solid #F1F5F9; border-radius:6px; transition:background 0.15s; }
.feature-row:last-child { border-bottom:none; }
.feature-row:hover { background:#F8FAFC; }
.fr-icon { font-size:1.2rem; flex-shrink:0; margin-top:1px; }
.fr-title { font-size:0.85rem !important; font-weight:800 !important; color:#0F172A !important; margin-bottom:0.15rem; }
.fr-desc { font-size:0.78rem !important; color:#64748B !important; line-height:1.5; }
.page-footer { text-align:center; padding:2rem 0 0.5rem; border-top:2px solid #DBEAFE; margin-top:2rem; font-size:0.76rem !important; color:#94A3B8 !important; }
@keyframes fadeUp { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
</style>"""
st.markdown(CSS, unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""<div style="padding:1.5rem 0 1.25rem;border-bottom:1px solid rgba(255,255,255,0.15);margin-bottom:1.25rem;">
    <div style="display:flex;align-items:center;gap:0.8rem;">
    <div style="font-size:1.8rem;width:44px;height:44px;background:rgba(255,255,255,0.15);border-radius:12px;display:flex;align-items:center;justify-content:center;">💻</div>
    <div><div style="font-size:1.05rem;font-weight:800;color:#fff !important;">{t("nav_title", "Device Advisor")}</div>
    <div style="font-size:0.68rem;color:#94A3B8 !important;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;">{t("nav_subtitle", "AI · Gemini")}</div>
    </div></div></div>""", unsafe_allow_html=True)
    
    # Minimal language selector
    selected_lang = st.selectbox(
        "🌐 Language / भाषा / భాష",
        ["English", "Hindi (हिंदी)", "Telugu (తెలుగు)"],
        index=["English", "Hindi (हिंदी)", "Telugu (తెలుగు)"].index(st.session_state.get("language", "English")),
        key="lang_selector"
    )
    if selected_lang != st.session_state["language"]:
        st.session_state["language"] = selected_lang
        st.rerun()

    st.markdown(f'<div style="font-size:0.62rem;font-weight:800;color:#94A3B8 !important;letter-spacing:0.22em;text-transform:uppercase;margin-bottom:0.5rem;">{t("nav_header", "Navigation")}</div>', unsafe_allow_html=True)
    st.page_link("app.py",                  label=t("nav_home", "🏠  Home"))
    st.page_link("pages/recommendation.py", label=t("nav_recs", "💻  Recommendations"))
    st.page_link("pages/comparison.py",     label=t("nav_compare", "⚔️  Compare Devices"))
    st.page_link("pages/about.py",          label=t("nav_about", "ℹ️  About"))

# ── Banner ────────────────────────────────────────────────────────────────────
st.markdown(f"""<div class="page-banner">
<div class="pb-label">Hackathon 2025</div>
<div class="pb-title">{t("about_banner_title", "ℹ️ About This Project")}</div>
<div class="pb-sub">{t("about_banner_sub", "Career Based Device Advisor AI — Built for Innovation")}</div>
</div>""", unsafe_allow_html=True)

# ── Overview + Problem ────────────────────────────────────────────────────────
ov_col, ps_col = st.columns([1, 1], gap="large")

with ov_col:
    st.markdown(f'<div class="sec-eyebrow">{t("about_sec1_eyebrow", "Section 01")}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-heading">{t("about_overview_title", "📋 Project Overview")}</div>', unsafe_allow_html=True)
    st.markdown(f"""<div class="info-card">
    <p style="font-size:0.92rem;line-height:1.8;color:#475569 !important;">
        {t("about_overview_card1", "Career Based Device Advisor AI is an intelligent laptop recommendation system that uses Google Gemini AI to analyse your career profile and suggest the most suitable laptops within your budget.")}
    </p>
    <p style="font-size:0.87rem;line-height:1.75;color:#64748B !important;margin-top:0.8rem;">
        {t("about_overview_card2", "Unlike generic recommendation engines, our system understands what you do — whether you're a Data Scientist running ML models, a Video Editor rendering 4K footage, or a College Student attending online classes — and maps those workloads directly to hardware requirements.")}
    </p>
    <div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:10px;padding:0.9rem 1rem;margin-top:1rem;">
        <div style="font-size:0.7rem;font-weight:700;color:#2563EB !important;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:0.5rem;">{t("about_overview_highlights", "Key Highlights")}</div>
        <div style="font-size:0.82rem;color:#475569 !important;line-height:1.7;">
            {t("about_overview_h1", "✅ AI-powered career-to-hardware mapping")}<br>
            {t("about_overview_h2", "✅ Real India market pricing in ₹ (Rupees)")}<br>
            {t("about_overview_h3", "✅ Future-proof scoring algorithm")}<br>
            {t("about_overview_h4", "✅ Side-by-side device comparison")}<br>
            {t("about_overview_h5", "✅ Built for Hackathon 2025")}
        </div>
    </div>
    </div>""", unsafe_allow_html=True)

with ps_col:
    st.markdown(f'<div class="sec-eyebrow">{t("about_sec2_eyebrow", "Section 02")}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-heading">{t("about_problem_title", "🎯 Problem Statement")}</div>', unsafe_allow_html=True)
    st.markdown(f"""<div class="problem-card">
    <p style="font-size:0.92rem;line-height:1.8;color:#475569 !important;">
        {t("about_problem_p1", "Choosing the right laptop is overwhelming. With hundreds of models across a wide price range, most buyers rely on generic reviews that don't account for their specific career needs.")}
    </p>
    <p style="font-size:0.87rem;line-height:1.75;color:#64748B !important;margin-top:0.75rem;">
        {t("about_problem_p2", "A Cybersecurity Engineer needs different specs than a Video Editor — yet most recommendation tools treat all buyers the same. Budget constraints in the Indian market (₹30K–₹2L) add another layer of complexity.")}
    </p>
    <p style="font-size:0.87rem;line-height:1.75;color:#64748B !important;margin-top:0.75rem;">
        {t("about_problem_p3", "Our solution uses Gemini AI to bridge the gap between career requirements and hardware specifications, delivering personalised, budget-aware recommendations instantly.")}
    </p>
    </div>""", unsafe_allow_html=True)

# ── Features ──────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("about_sec3_eyebrow", "Section 03")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("about_features_title", "✨ Key Features")}</div>', unsafe_allow_html=True)

f1, f2 = st.columns(2, gap="large")
FEATURES_L = [
    ("🎯", t("about_f1_title", "Career-Aware AI"),       t("about_f1_desc", "Maps your specific career role to hardware requirements using Gemini")),
    ("💰", t("about_f2_title", "India Budget Matching"),  t("about_f2_desc", "Covers the full ₹30,000–₹2,00,000 Indian laptop market")),
    ("📈", t("about_f3_title", "Future-Proof Scoring"),   t("about_f3_desc", "Scores each laptop's longevity for your usage duration")),
    ("🏷️", t("about_f4_title", "Spec Recommendation"),    t("about_f4_desc", "Generates ideal CPU/RAM/GPU/Storage specs for your profile")),
]
FEATURES_R = [
    ("⚔️", t("about_f5_title", "Device Comparison"),   t("about_f5_desc", "Head-to-head comparison table with radar charts and winner verdict")),
    ("🤖", t("about_f6_title", "Gemini Integration"),   t("about_f6_desc", "Powered by Google Gemini API for intelligent AI reasoning")),
    ("📊", t("about_f7_title", "Visual Analytics"),     t("about_f7_desc", "Interactive Plotly charts for capability profiles and scores")),
    ("⚡", t("about_f8_title", "Instant Results"),      t("about_f8_desc", "Real-time analysis with mock fallback for offline demos")),
]
with f1:
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    for icon, title, desc in FEATURES_L:
        st.markdown(f"""<div class="feature-row">
        <span class="fr-icon">{icon}</span>
        <div><div class="fr-title">{title}</div><div class="fr-desc">{desc}</div></div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
with f2:
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    for icon, title, desc in FEATURES_R:
        st.markdown(f"""<div class="feature-row">
        <span class="fr-icon">{icon}</span>
        <div><div class="fr-title">{title}</div><div class="fr-desc">{desc}</div></div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Technologies ──────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("about_sec4_eyebrow", "Section 04")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("about_tech_title", "🛠️ Technologies Used")}</div>', unsafe_allow_html=True)

TECH = [
    ("🌊", t("tech_streamlit", "Streamlit"), t("tech_streamlit_desc", "Web App Framework")),
    ("🐍", t("tech_python", "Python 3.11"), t("tech_python_desc", "Core Language")),
    ("🤖", t("tech_gemini", "Google Gemini"), t("tech_gemini_desc", "AI Engine")),
    ("🐼", t("tech_pandas", "Pandas"), t("tech_pandas_desc", "Data Handling")),
    ("📊", t("tech_plotly", "Plotly"), t("tech_plotly_desc", "Visualizations")),
    ("🎨", t("tech_css", "Custom CSS"), t("tech_css_desc", "UI Design"))
]
tech_html = "".join([
    f'<div class="tech-pill"><span>{icon}</span><div><div style="font-size:0.84rem;font-weight:700;color:#1E3A8A !important;">{name}</div><div style="font-size:0.68rem;color:#64748B !important;">{desc}</div></div></div>'
    for icon, name, desc in TECH
])
st.markdown(f'<div style="background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:1.5rem;box-shadow:0 2px 8px rgba(15,23,42,0.04);">{tech_html}</div>', unsafe_allow_html=True)

# ── Team ──────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("about_sec5_eyebrow", "Section 05")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("about_team_title", "👥 Team Information")}</div>', unsafe_allow_html=True)

TEAM = [
    ("👤", t("about_team1_name", "Team Member 1"), t("about_team1_role", "Streamlit UI Developer"), t("about_team1_desc", "Built the frontend, navigation, and CSS design system")),
    ("🤖", t("about_team2_name", "Team Member 2"), t("about_team2_role", "AI Engineer"), t("about_team2_desc", "Integrated Gemini API and built analyze_requirements()")),
    ("💻", t("about_team3_name", "Team Member 3"), t("about_team3_role", "Recommendation Engine"), t("about_team3_desc", "Developed recommend_devices() and laptop database")),
    ("🎨", t("about_team4_name", "Team Member 4"), t("about_team4_role", "Data & Testing"), t("about_team4_desc", "Managed datasets, testing, and future-proof scoring")),
]
t_cols = st.columns(4, gap="medium")
for col, (icon, name, role, tasks) in zip(t_cols, TEAM):
    col.markdown(f"""<div class="team-card">
    <span class="tc-avatar">{icon}</span>
    <div class="tc-name">{name}</div>
    <div class="tc-role">{role}</div>
    <div class="tc-tasks">{tasks}</div>
    </div>""", unsafe_allow_html=True)

# ── CTA ───────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
_, cta, _ = st.columns([1,2,1])
with cta:
    if st.button(t("about_try_now", "🚀  Try the Advisor Now"), use_container_width=True): st.switch_page("app.py")

st.markdown("""<style>.stButton button,.stButton button *,.stButton button p,.stButton button span,.stButton button div{color:#fff !important;-webkit-text-fill-color:#fff !important;}</style>""", unsafe_allow_html=True)
st.markdown(f'<br><div class="page-footer">{t("about_footer", "Career Device Advisor AI · About · Hackathon 2025 · Powered by Google Gemini")}</div>', unsafe_allow_html=True)
