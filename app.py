"""
Career Based Device Advisor AI — Home Page
"""

import streamlit as st
import sys, os

sys.path.insert(0, os.path.dirname(__file__))

if "language" not in st.session_state:
    st.session_state["language"] = "English"

from utils.translations import t

st.set_page_config(
    page_title="Career Device Advisor AI",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"Get Help": None, "Report a bug": None, "About": None},
)

# ─── Helper ──────────────────────────────────────────────────────────────────
def fmt_inr(n: int) -> str:
    s = str(int(n))
    if len(s) <= 3:
        return f"₹{s}"
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.insert(0, rest)
    return "₹" + ",".join(parts) + "," + last3

# ─── CSS ─────────────────────────────────────────────────────────────────────
def device_record_for_ui(device: dict) -> dict:
    """Convert recommendation-engine fields into the card fields used by pages."""

    ram = int(device.get("ram", 0) or 0)
    storage = int(device.get("storage", 0) or 0)
    battery = int(device.get("battery", 0) or 0)
    future_score = int(device.get("future_proof_score", 70) or 70)
    match_score = int(min(99, max(60, round(float(device.get("suitability_score", future_score) or future_score)))))
    gpu = str(device.get("gpu", "Integrated Graphics"))
    has_discrete_gpu = any(token in gpu.lower() for token in ("nvidia", "rtx", "gtx", "radeon rx", "arc a"))

    return {
        "name": device.get("name", "Unknown Laptop"),
        "brand": device.get("brand", "Unknown"),
        "category": device.get("category", "Recommended"),
        "price": int(device.get("price", 0) or 0),
        "cpu": device.get("cpu", "Modern CPU"),
        "ram": f"{ram} GB RAM",
        "storage": f"{storage} GB SSD",
        "gpu": gpu,
        "display": "Full HD display",
        "battery_life": f"{battery} hrs",
        "weight": "Not specified",
        "os": "Windows/macOS/Linux",
        "match_score": match_score,
        "future_proof_score": future_score,
        "pros": [
            f"{ram} GB RAM",
            f"{storage} GB SSD",
            "Dedicated GPU" if has_discrete_gpu else "Efficient graphics",
        ],
        "cons": ["Check exact display and weight before buying"],
    }


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* ── Reset & Base ── */
* { font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important; box-sizing: border-box; letter-spacing: 0 !important; }
.material-icons,
.material-symbols-outlined,
.material-symbols-rounded,
.material-symbols-sharp {
    font-family: 'Material Symbols Rounded', 'Material Symbols Outlined', 'Material Icons' !important;
    font-weight: normal !important;
    font-style: normal !important;
    letter-spacing: normal !important;
    text-transform: none !important;
}

/* ── Hide Streamlit chrome ── */
[data-testid="stDeployButton"]   { display: none !important; }
[data-testid="stToolbar"]        { display: none !important; }

#MainMenu                        { display: none !important; }
footer                           { display: none !important; }
[data-testid="stHeader"]         { background: transparent !important; }

/* ── App Background ── */
.stApp { background: #F8FAFC; min-height: 100vh; color: #0F172A !important; }
.main .block-container { background: transparent; padding: 1.5rem 2.5rem 3rem; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0F172A !important;
    border-right: none;
    box-shadow: 4px 0 24px rgba(15,23,42,0.15);
    min-width: 19rem !important;
    width: 19rem !important;
    visibility: visible !important;
    opacity: 1 !important;
    transform: translateX(0) !important;
    z-index: 999 !important;
}
[data-testid="stSidebarCollapseButton"] { display: none !important; }
[data-testid="stSidebar"] * { color: #F0F9FF !important; }
[data-testid="stSidebar"] strong { color: #ffffff !important; }

/* Nav links in sidebar — high contrast on dark blue */
[data-testid="stSidebar"] [data-testid="stPageLink"] a,
[data-testid="stSidebar"] [data-testid="stPageLink"] p,
[data-testid="stSidebar"] [data-testid="stPageLink"] span {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    transition: all 0.2s !important;
    border-radius: 8px !important;
}
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover a,
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover p,
[data-testid="stSidebar"] [data-testid="stPageLink"]:hover span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    background: rgba(255,255,255,0.14) !important;
}
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.2) !important; }

/* ── Global text ── */
.stApp p, .stApp li, .stApp span { color: #475569; }
.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp h5, .stApp h6 { color: #0F172A !important; letter-spacing: -0.02em !important; font-weight: 800 !important; }
.stApp strong { color: #0F172A !important; font-weight: 700 !important; }
label { color: #0F172A !important; font-weight: 700 !important; font-size: 0.9rem !important; }

/* ── Buttons ── */
.stButton button,
div[data-testid="stButton"] button {
    background: #2563EB !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2rem !important;
    font-size: 0.92rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.03em !important;
    transition: all 0.25s ease !important;
    box-shadow: 0 4px 18px rgba(29,78,216,0.35) !important;
    min-height: 44px !important;
}
.stButton button p, .stButton button span,
.stButton button div, .stButton button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-weight: 700 !important;
    font-size: 0.92rem !important;
}
.stButton button:hover {
    background: #1D4ED8 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(29,78,216,0.45) !important;
}
.stButton button:active { transform: translateY(0) !important; }

/* ── Widgets ── */
div[data-baseweb="select"] > div {
    background: #ffffff !important; border-color: #E2E8F0 !important;
    border-radius: 10px !important; transition: border-color 0.2s !important;
    color: #0F172A !important;
}
div[data-baseweb="select"] > div:hover { border-color: #94A3B8 !important; }
div[data-baseweb="select"] > div:focus-within { border-color: #2563EB !important; box-shadow: 0 0 0 3px rgba(37,99,235,0.2) !important; }
.stSlider [data-baseweb="slider"] { padding: 0.5rem 0; }
div[data-baseweb="slider"] [role="slider"] { background: #2563EB !important; border-color: #2563EB !important; }
div[data-baseweb="slider"] > div > div { background: #2563EB !important; }
.stMultiSelect [data-baseweb="tag"] { background: #F1F5F9 !important; border: 1px solid #E2E8F0 !important; border-radius: 6px !important; }
.stMultiSelect [data-baseweb="tag"] span { color: #0F172A !important; -webkit-text-fill-color: #0F172A !important; }
[data-testid="stCheckbox"] span { color: #475569 !important; }

/* ── Expander ── */
[data-testid="stExpander"] { border: 1px solid #E2E8F0 !important; border-radius: 10px !important; background: #ffffff !important; }
[data-testid="stExpander"] summary { color: #0F172A !important; font-weight: 600 !important; }
[data-testid="stExpander"] summary:hover { background: #F8FAFC !important; }

/* ── Metric ── */
[data-testid="stMetric"] {
    background: #ffffff; border: 1px solid #E2E8F0; border-radius: 12px;
    padding: 1.1rem 1.3rem; box-shadow: 0 2px 8px rgba(15,23,42,0.04);
    transition: all 0.2s;
}
[data-testid="stMetric"]:hover { box-shadow: 0 6px 24px rgba(59,130,246,0.16); transform: translateY(-2px); }
[data-testid="stMetricLabel"] { color: #2563EB !important; font-size: 0.72rem !important; font-weight: 700 !important; text-transform: uppercase !important; letter-spacing: 0.08em !important; }
[data-testid="stMetricValue"] { color: #0F172A !important; font-weight: 900 !important; letter-spacing: -0.02em !important; }

/* ── Progress bar ── */
.stProgress > div > div { background: #2563EB !important; border-radius: 99px !important; }
.stProgress > div { background: #E2E8F0 !important; border-radius: 99px !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #F8FAFC; }
::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #94A3B8; }

/* ── Hero ── */
.hero-section {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    border-radius: 20px; padding: 3rem 3.5rem;
    display: flex; align-items: center; justify-content: space-between;
    margin-bottom: 2.5rem; overflow: hidden; position: relative;
    box-shadow: 0 10px 30px rgba(15,23,42,0.15);
    animation: heroSlide 0.6s ease both;
}
.hero-section::before {
    content: ''; position: absolute; right: -80px; top: -80px;
    width: 320px; height: 320px;
    border: 2px solid rgba(255,255,255,0.08); border-radius: 50%;
}
.hero-section::after {
    content: ''; position: absolute; right: 60px; bottom: -40px;
    width: 160px; height: 160px;
    border: 2px solid rgba(255,255,255,0.06); border-radius: 50%;
}
.hero-badge {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: rgba(255,255,255,0.15); border: 1px solid rgba(255,255,255,0.25);
    border-radius: 99px; padding: 0.3rem 0.9rem;
    font-size: 0.72rem !important; color: #BAE6FD !important;
    font-weight: 600 !important; letter-spacing: 0.06em; margin-bottom: 1rem;
}
.hero-title {
    font-size: 2.4rem !important; font-weight: 900 !important;
    color: #ffffff !important; line-height: 1.12; letter-spacing: -0.03em !important;
    margin: 0 0 0.8rem !important;
}
.hero-sub {
    font-size: 1.05rem !important; color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-weight: 700 !important;
    line-height: 1.7 !important; max-width: 440px; margin: 0 !important;
}
.hero-icon {
    font-size: 6rem; line-height: 1; position: relative; z-index: 2;
    filter: drop-shadow(0 8px 20px rgba(0,0,0,0.3));
    animation: floatIcon 4s ease-in-out infinite;
}
.hero-chips { display: flex; gap: 0.6rem; margin-top: 1.5rem; flex-wrap: wrap; }
.hero-chip {
    background: rgba(255,255,255,0.2) !important; border: 1.5px solid rgba(255,255,255,0.45) !important;
    border-radius: 6px; padding: 0.28rem 0.8rem;
    font-size: 0.74rem !important; color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-weight: 700 !important;
    transition: all 0.2s;
}
.hero-chip:hover { background: rgba(255,255,255,0.32) !important; }

/* ── Cards ── */
.feature-card {
    background: #ffffff; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 1.5rem; height: 100%; text-align: center;
    transition: all 0.25s ease; box-shadow: 0 2px 8px rgba(15,23,42,0.04);
    position: relative; overflow: hidden; cursor: default;
}
.feature-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: #2563EB;
    transform: scaleX(0); transform-origin: left; transition: transform 0.3s;
}
.feature-card:hover { box-shadow: 0 10px 32px rgba(15,23,42,0.08); transform: translateY(-4px); border-color: #CBD5E1; }
.feature-card:hover::before { transform: scaleX(1); }
.fc-icon  { font-size: 2.2rem; display: block; margin-bottom: 0.7rem; }
.fc-title { font-size: 0.9rem !important; font-weight: 800 !important; color: #0F172A !important; margin-bottom: 0.4rem; }
.fc-desc  { font-size: 0.78rem !important; color: #64748B !important; line-height: 1.55; }

/* ── Form card ── */
.form-card {
    background: transparent;
    border: none;
    padding: 0;
    margin: 0;
    min-height: auto;
    height: auto;
    box-shadow: none;
}
.form-section-head {
    font-size: 0.78rem !important; font-weight: 800 !important;
    color: #0F172A !important; text-transform: uppercase;
    letter-spacing: 0.12em; margin: 1.25rem 0 0.6rem !important;
    padding-top: 1rem; border-top: 1px solid #F1F5F9;
    display: flex; align-items: center; gap: 0.4rem;
}
.form-section-head:first-of-type { margin-top: 0 !important; padding-top: 0; border-top: none; }

/* ── Budget badge ── */
.budget-display {
    background: #F8FAFC;
    border: 1px solid #E2E8F0; border-radius: 12px;
    padding: 0.7rem 1.2rem; display: flex; align-items: center; gap: 0.8rem;
    margin-top: 0.5rem; transition: all 0.2s;
}
.budget-display:hover { border-color: #94A3B8; }
.budget-label { font-size: 0.72rem !important; font-weight: 700 !important; color: #64748B !important; text-transform: uppercase; letter-spacing: 0.1em; }
.budget-sep   { width: 1px; height: 20px; background: #E2E8F0; }
.budget-value { font-size: 1.2rem !important; font-weight: 900 !important; color: #0F172A !important; letter-spacing: -0.02em; }
.budget-tier  { font-size: 0.72rem !important; font-weight: 600 !important; margin-left: auto; }

/* ── Section headers ── */
.sec-eyebrow {
    font-size: 0.68rem !important; font-weight: 700 !important;
    letter-spacing: 0.2em; text-transform: uppercase; color: #2563EB !important;
    display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.4rem;
}
.sec-eyebrow::before { content: ''; display: inline-block; width: 18px; height: 2px; background: #2563EB; border-radius: 2px; }
.sec-heading { font-size: 1.4rem !important; font-weight: 800 !important; color: #0F172A !important; margin: 0 0 1.5rem !important; letter-spacing: -0.02em; }

/* ── Sidebar info ── */
.sb-step { display: flex; align-items: flex-start; gap: 0.7rem; padding: 0.4rem 0; font-size: 0.83rem !important; color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; line-height: 1.4; }
.sb-step span { color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 700 !important; }
.sb-step-num { min-width: 22px; height: 22px; border-radius: 50%; background: rgba(255,255,255,0.3) !important; border: 1px solid rgba(255,255,255,0.45) !important; color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-size: 0.65rem !important; font-weight: 800 !important; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }

/* ── Footer ── */
.page-footer { text-align: center; padding: 2rem 0 0.5rem; border-top: 2px solid #DBEAFE; margin-top: 2rem; font-size: 0.76rem !important; color: #94A3B8 !important; }

/* ── Animations ── */
@keyframes heroSlide { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
@keyframes floatIcon { 0%,100% { transform: translateY(0) rotate(-3deg); } 50% { transform: translateY(-12px) rotate(3deg); } }
@keyframes fadeUp { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
.form-card { animation: fadeUp 0.45s ease both; }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="padding:1.5rem 0 1.25rem; border-bottom:1px solid rgba(255,255,255,0.15); margin-bottom:1.25rem;">
        <div style="display:flex; align-items:center; gap:0.8rem;">
            <div style="font-size:1.8rem; width:44px; height:44px; background:rgba(255,255,255,0.15);
                        border-radius:12px; display:flex; align-items:center; justify-content:center;">💻</div>
            <div>
                <div style="font-size:1.05rem; font-weight:800; color:#ffffff !important; letter-spacing:-0.02em;">{t("nav_title", "Device Advisor")}</div>
                <div style="font-size:0.68rem; color:#94A3B8 !important; font-weight:700; letter-spacing:0.08em; text-transform:uppercase;">{t("nav_subtitle", "AI · Gemini")}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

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

    st.markdown(f'<div style="font-size:0.62rem;font-weight:800;color:#93C5FD !important;letter-spacing:0.22em;text-transform:uppercase;margin-bottom:0.5rem;">{t("nav_header", "Navigation")}</div>', unsafe_allow_html=True)
    st.page_link("app.py",                  label=t("nav_home", "🏠  Home"))
    st.page_link("pages/recommendation.py", label=t("nav_recs", "💻  Recommendations"))
    st.page_link("pages/comparison.py",     label=t("nav_compare", "⚔️  Compare Devices"))
    st.page_link("pages/about.py",          label=t("nav_about", "ℹ️  About"))

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.62rem;font-weight:800;color:#93C5FD !important;letter-spacing:0.22em;text-transform:uppercase;margin-bottom:0.5rem;">{t("how_it_works", "How It Works")}</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.22);border-radius:10px;padding:0.9rem 1rem;">
        <div class="sb-step"><span class="sb-step-num">1</span><span>{t("step_1", "Select your career role")}</span></div>
        <div class="sb-step"><span class="sb-step-num">2</span><span>{t("step_2", "Set your budget &amp; duration")}</span></div>
        <div class="sb-step"><span class="sb-step-num">3</span><span>{t("step_3", "Choose primary tasks")}</span></div>
        <div class="sb-step"><span class="sb-step-num">4</span><span>{t("step_4", "Get AI recommendations")}</span></div>
        <div class="sb-step"><span class="sb-step-num">5</span><span>{t("step_5", "Compare devices")}</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background:rgba(59,130,246,0.2);border:1px solid rgba(59,130,246,0.3);border-radius:10px;padding:0.8rem 1rem;">
        <div style="font-size:0.7rem;font-weight:700;color:#BAE6FD !important;margin-bottom:0.3rem;">{t("powered_by", "🤖 Powered By")}</div>
        <div style="font-size:0.8rem;color:#E0F2FE !important;font-weight:600;">Google Gemini API</div>
        <div style="font-size:0.7rem;color:#94A3B8 !important;margin-top:2px;">Streamlit · Python · Pandas</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.62rem;font-weight:800;color:#94A3B8 !important;letter-spacing:0.22em;text-transform:uppercase;margin-bottom:0.5rem;">{t("ai_settings", "AI Settings")}</div>', unsafe_allow_html=True)
    with st.expander(t("config_ai", "⚙️ Configure AI Provider"), expanded=False):
        provider_name = st.selectbox(t("provider", "Provider"), ["Gemini", "Ollama"], key="ai_provider")
        if provider_name == "Gemini":
            st.text_input(t("api_key_label", "API Key (BYOK)"), type="password", placeholder=t("api_key_placeholder", "Optional (uses .env if blank)"), key="gemini_api_key")
        else:
            st.text_input(t("ollama_url", "Ollama Base URL"), value="http://localhost:11434", key="ollama_base_url")
            st.text_input(t("ollama_model", "Ollama Model"), value="llama3", key="ollama_model")


# ─── Hero Section ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero-section">
    <div>
        <div class="hero-badge">{t("hero_badge", "🚀 Hackathon 2025 Project")}</div>
        <div class="hero-title">{t("hero_title", "Career Based<br>Device Advisor AI")}</div>
        <p class="hero-sub">
            {t("hero_sub", "Find the perfect laptop based on your career goals and budget. Powered by Google Gemini for intelligent recommendations.")}
        </p>
        <div class="hero-chips">
            <span class="hero-chip">{t("hero_chip_ai", "AI-Powered")}</span>
            <span class="hero-chip">{t("hero_chip_pricing", "India Pricing (Rs.)")}</span>
            <span class="hero-chip">{t("hero_chip_laptops", "10+ Laptops")}</span>
            <span class="hero-chip">{t("hero_chip_future", "Future-Proof Score")}</span>
        </div>
    </div>
    <div class="hero-icon">💻</div>
</div>
""", unsafe_allow_html=True)

# ─── Feature Cards ────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4, gap="small")
for col, (icon, title_key, title_def, desc_key, desc_def) in zip([c1, c2, c3, c4], [
    ("🎯", "feat_1_title", "Role-Aware AI",       "feat_1_desc", "Maps your career path to the right hardware specs"),
    ("💰", "feat_2_title", "Budget Matching",     "feat_2_desc", "Finds the best laptops within your ₹ budget range"),
    ("📈", "feat_3_title", "Future-Proof Score",  "feat_3_desc", "Rates long-term value so you invest with confidence"),
    ("⚔️", "feat_4_title", "Device Comparison",   "feat_4_desc", "Side-by-side comparison with winner recommendation"),
]):
    col.markdown(f"""
    <div class="feature-card">
        <span class="fc-icon">{icon}</span>
        <div class="fc-title">{t(title_key, title_def)}</div>
        <div class="fc-desc">{t(desc_key, desc_def)}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── Form ─────────────────────────────────────────────────────────────────────
left, right = st.columns([1, 1], gap="large")

CAREER_ROLES = [
    t("role_Software Developer", "💻 Software Developer"),
    t("role_AI Engineer", "🤖 AI Engineer"),
    t("role_Data Scientist", "📊 Data Scientist"),
    t("role_Cybersecurity Engineer", "🔐 Cybersecurity Engineer"),
    t("role_Video Editor", "🎬 Video Editor"),
    t("role_College Student", "🎓 College Student"),
]
TASKS_RAW = ["Coding", "AI/ML", "Gaming", "Video Editing", "Android Development", "Office Work"]
TASKS_DISPLAY = [t(f"task_{task}", task) for task in TASKS_RAW]
DURATIONS = [
    t("dur_1 Year", "1 Year"),
    t("dur_2 Years", "2 Years"),
    t("dur_3 Years", "3 Years"),
    t("dur_4 Years", "4 Years"),
    t("dur_5 Years", "5 Years"),
]

# Map back to English for backend
ROLE_MAP_TO_ENGLISH = {
    t("role_Software Developer", "💻 Software Developer"): "Software Developer",
    t("role_AI Engineer", "🤖 AI Engineer"): "AI Engineer",
    t("role_Data Scientist", "📊 Data Scientist"): "Data Scientist",
    t("role_Cybersecurity Engineer", "🔐 Cybersecurity Engineer"): "Cybersecurity Engineer",
    t("role_Video Editor", "🎬 Video Editor"): "Video Editor",
    t("role_College Student", "🎓 College Student"): "College Student",
}
TASK_MAP_TO_ENGLISH = {
    t(f"task_{task}", task): task for task in TASKS_RAW
}
DURATION_MAP_TO_ENGLISH = {
    t("dur_1 Year", "1 Year"): "1 Year",
    t("dur_2 Years", "2 Years"): "2 Years",
    t("dur_3 Years", "3 Years"): "3 Years",
    t("dur_4 Years", "4 Years"): "4 Years",
    t("dur_5 Years", "5 Years"): "5 Years",
}

default_tasks = [t("task_Coding", "Coding")]

with left:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)

    st.markdown(f'<div class="form-section-head">{t("career_role_label", "👤 Career Role")}</div>', unsafe_allow_html=True)
    career_role = st.selectbox("Select your career role", CAREER_ROLES, key="career_role_input",
                                label_visibility="collapsed")

    st.markdown(f'<div class="form-section-head">{t("usage_duration_label", "📅 Usage Duration")}</div>', unsafe_allow_html=True)
    usage_duration = st.selectbox("How long will you use this device?", DURATIONS,
                                   index=1, key="usage_duration_input", label_visibility="collapsed")

    st.markdown(f'<div class="form-section-head">{t("budget_label", "💰 Budget (₹)")}</div>', unsafe_allow_html=True)
    budget = st.slider("budget_slider", 30000, 200000, 75000, step=5000,
                       label_visibility="collapsed", key="budget_input")

    if budget < 50000:      tier, tier_color = t("budget_tier_entry", "Entry Level"), "#64748B"
    elif budget < 80000:    tier, tier_color = t("budget_tier_mid", "Mid Range"),   "#3B82F6"
    elif budget < 130000:   tier, tier_color = t("budget_tier_upper", "Upper Mid"),   "#8B5CF6"
    elif budget < 170000:   tier, tier_color = t("budget_tier_premium", "Premium"),     "#F59E0B"
    else:                   tier, tier_color = t("budget_tier_ultra", "Ultra Premium"),"#EF4444"

    st.markdown(f"""
    <div class="budget-display">
        <span class="budget-label">{t("budget_metric", "Budget")}</span>
        <span class="budget-sep"></span>
        <span class="budget-value">{fmt_inr(budget)}</span>
        <span class="budget-tier" style="color:{tier_color} !important;">{tier}</span>
    </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="form-section-head">{t("primary_tasks_label", "🎯 Primary Tasks")}</div>', unsafe_allow_html=True)
    st.markdown(f'<p style="font-size:0.78rem;color:#64748B;margin:0 0 0.8rem;">{t("primary_tasks_sub", "Select all tasks you\'ll use this laptop for")}</p>', unsafe_allow_html=True)

    selected_tasks = st.multiselect(
        "tasks", TASKS_DISPLAY, default=default_tasks,
        label_visibility="collapsed", key="selected_tasks_input",
    )

    if selected_tasks:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f'<div class="form-section-head">{t("selection_summary_label", "📋 Selection Summary")}</div>', unsafe_allow_html=True)
        role_clean = career_role
        for prefix in ["💻 ", "🤖 ", "📊 ", "🔐 ", "🎬 ", "🎓 "]:
            if role_clean.startswith(prefix):
                role_clean = role_clean[len(prefix):]
        st.markdown(f"""
        <div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:10px;padding:0.9rem 1rem;font-size:0.83rem;">
            <div style="margin-bottom:0.3rem;"><strong style="color:#0F172A !important;">{t("summary_role", "Role:")}</strong> <span style="color:#475569 !important;">{role_clean}</span></div>
            <div style="margin-bottom:0.3rem;"><strong style="color:#0F172A !important;">{t("summary_budget", "Budget:")}</strong> <span style="color:#2563EB !important;font-weight:700;">{fmt_inr(budget)}</span></div>
            <div style="margin-bottom:0.3rem;"><strong style="color:#0F172A !important;">{t("summary_duration", "Duration:")}</strong> <span style="color:#475569 !important;">{usage_duration}</span></div>
            <div><strong style="color:#0F172A !important;">{t("summary_tasks", "Tasks:")}</strong> <span style="color:#475569 !important;">{", ".join(selected_tasks)}</span></div>
        </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ─── CTA Button ───────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
_, btn_c, _ = st.columns([1, 2, 1])
with btn_c:
    clicked = st.button(t("btn_generate", "🚀  Generate Recommendations"), use_container_width=True, type="primary")

# Final button text override
st.markdown("""<style>
.stButton button, .stButton button *, .stButton button p, .stButton button span, .stButton button div {
    color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
}
</style>""", unsafe_allow_html=True)

if clicked:
    if not selected_tasks:
        st.warning(t("warning_select_task", "⚠️ Please select at least one task to get accurate recommendations."))
    else:
        eng_role = ROLE_MAP_TO_ENGLISH.get(career_role, "Software Developer")
        eng_tasks = [TASK_MAP_TO_ENGLISH.get(task, "Coding") for task in selected_tasks]
        eng_duration = DURATION_MAP_TO_ENGLISH.get(usage_duration, "2 Years")

        st.session_state["career_role"]    = eng_role
        st.session_state["budget"]         = budget
        st.session_state["usage_duration"] = eng_duration
        st.session_state["selected_tasks"] = eng_tasks

        spinner_msg = t("spinner_analyzing", "🤖 Analysing your requirements with {provider} AI…").replace("{provider}", st.session_state.get('ai_provider', 'Gemini'))
        with st.spinner(spinner_msg):
            try:
                from utils.ai_engine import analyze_user_requirements
                provider = st.session_state.get("ai_provider", "Gemini")
                api_key = st.session_state.get("gemini_api_key", "")
                base_url = st.session_state.get("ollama_base_url", "http://localhost:11434")
                model = st.session_state.get("ollama_model", "llama3")
                
                analysis = analyze_user_requirements(
                    career_role=eng_role,
                    budget=budget,
                    usage_duration=eng_duration,
                    tasks=", ".join(eng_tasks),
                    provider=provider,
                    api_key=api_key,
                    base_url=base_url,
                    model=model,
                    language=st.session_state.get("language", "English")
                )
                if "error" in analysis:
                    raise Exception(analysis["error"])
            except Exception as e:
                st.toast(f"AI Analysis fallback: {str(e)}", icon="⚠️")
                mock_reasoning_template = t("mock_reasoning", "Based on your profile as a {role} with a budget of {budget}, these specs will handle {tasks} efficiently while remaining future-proof for {duration}.")
                analysis = {
                    "recommended_specs": {
                        "Processor (CPU)": t("mock_cpu", "Intel Core i5/i7 or AMD Ryzen 5/7"),
                        "Memory (RAM)":    t("mock_ram", "16 GB DDR4/DDR5"),
                        "Storage":         t("mock_storage", "512 GB NVMe SSD"),
                        "Graphics (GPU)":  t("mock_gpu", "Dedicated GPU preferred"),
                        "Display":         t("mock_display", "15.6\" FHD IPS 120Hz+"),
                        "Battery":         t("mock_battery", "6+ hours"),
                        "Weight":          t("mock_weight", "Under 2.5 kg"),
                        "Operating System": t("mock_os", "Windows 11 Home"),
                    },
                    "reasoning": mock_reasoning_template.format(
                        role=t(f"role_{eng_role}", eng_role),
                        budget=fmt_inr(budget),
                        tasks=", ".join([t(f"task_{task}", task) for task in eng_tasks]),
                        duration=t(f"dur_{eng_duration}", eng_duration)
                    ),
                    "future_proof_score": 78,
                    "priority_features": eng_tasks[:4],
                    "warnings": [],
                }

        curating_msg = t("spinner_curating", "💻 Curating the best laptops for your budget…")
        with st.spinner(curating_msg):
            try:
                from backend.services import infer_recommendation_inputs
                from utils.recommendation_engine import recommend_devices

                min_ram, preferred_cpu, gpu_required = infer_recommendation_inputs(eng_role, eng_tasks)
                recommendations = recommend_devices(budget, min_ram, preferred_cpu, gpu_required)
                devices = [device_record_for_ui(device) for device in recommendations.to_dict(orient="records")]
            except Exception:
                devices = []

        st.session_state["analysis"] = analysis
        st.session_state["devices"]  = devices
        st.session_state["analyzed"] = True
        st.success(t("analysis_ready", "✅ Recommendations ready! Navigate to **Recommendations** page."))
        st.balloons()

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f'<div class="sec-eyebrow">{t("quick_summary", "Quick Summary")}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="sec-heading" style="margin-bottom:1rem;">{t("analysis_results", "Analysis Results")}</div>', unsafe_allow_html=True)
        m1, m2, m3, m4 = st.columns(4)
        m1.metric(t("future_proof_metric", "🎯 Future-Proof Score"), f"{analysis['future_proof_score']}/100")
        m2.metric(t("devices_found_metric", "💻 Devices Found"),      len(devices) if devices else "10+")
        m3.metric(t("usage_duration_metric", "📅 Usage Duration"),     t(f"dur_{eng_duration}", eng_duration))
        m4.metric(t("budget_metric", "💰 Budget"),             fmt_inr(budget))

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"""
<div class="page-footer">
    {t("footer_text", "Career Based Device Advisor AI &nbsp;·&nbsp; Hackathon 2025 &nbsp;·&nbsp; Powered by Google Gemini &nbsp;·&nbsp; Built with Streamlit")}
</div>""", unsafe_allow_html=True)
