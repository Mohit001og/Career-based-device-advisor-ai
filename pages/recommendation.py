"""
Recommendations Page — Career Device Advisor AI
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

if "language" not in st.session_state:
    st.session_state["language"] = "English"

import importlib
import utils.translations
importlib.reload(utils.translations)
from utils.translations import t, get_theme_css, translate_text

st.set_page_config(page_title="Recommendations | Device Advisor AI", page_icon="💻",
                   layout="wide", initial_sidebar_state="expanded",
                   menu_items={"Get Help":None,"Report a bug":None,"About":None})

def fmt_inr(n):
    s = str(int(n)); last3 = s[-3:]; rest = s[:-3]
    parts = []
    while len(rest) > 2: parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return "₹" + (",".join(parts) + "," if parts else "") + last3

MOCK_DEVICES = [
    {"name":"Lenovo IdeaPad Slim 3","brand":"Lenovo","category":"Budget","price":37990,"cpu":"AMD Ryzen 5 5500U","ram":"8 GB DDR4","storage":"512 GB SSD","gpu":"AMD Radeon Graphics","display":"15.6\" FHD IPS","battery_life":"8 hrs","weight":"1.65 kg","os":"Windows 11","match_score":72,"future_proof_score":65,"pros":["Affordable","Good battery","Light"],"cons":["Integrated GPU","Basic build"]},
    {"name":"ASUS VivoBook 15 OLED","brand":"ASUS","category":"Value","price":49990,"cpu":"Intel Core i5-1235U","ram":"8 GB DDR4","storage":"512 GB NVMe","gpu":"Intel Iris Xe","display":"15.6\" FHD OLED","battery_life":"7 hrs","weight":"1.8 kg","os":"Windows 11","match_score":75,"future_proof_score":70,"pros":["OLED display","Good value","Decent CPU"],"cons":["Plastic body","No dGPU"]},
    {"name":"HP Pavilion 15","brand":"HP","category":"Mid-Range","price":64990,"cpu":"Intel Core i5-12500H","ram":"16 GB DDR4","storage":"512 GB NVMe","gpu":"NVIDIA MX550 (2 GB)","display":"15.6\" FHD IPS 144Hz","battery_life":"7 hrs","weight":"2.04 kg","os":"Windows 11","match_score":80,"future_proof_score":74,"pros":["Dedicated GPU","16 GB RAM","144Hz"],"cons":["Average battery","Slightly heavy"]},
    {"name":"Dell Inspiron 15 5000","brand":"Dell","category":"Mid-Range","price":72990,"cpu":"Intel Core i7-1255U","ram":"16 GB DDR4","storage":"1 TB SSD","gpu":"Intel Iris Xe","display":"15.6\" FHD IPS","battery_life":"9 hrs","weight":"1.76 kg","os":"Windows 11","match_score":82,"future_proof_score":76,"pros":["1 TB storage","Long battery","16 GB RAM"],"cons":["No dGPU","Basic design"]},
    {"name":"ASUS TUF Gaming F15","brand":"ASUS","category":"Gaming","price":89990,"cpu":"Intel Core i5-12500H","ram":"16 GB DDR5","storage":"512 GB NVMe","gpu":"NVIDIA RTX 3050 (4 GB)","display":"15.6\" FHD IPS 144Hz","battery_life":"5 hrs","weight":"2.2 kg","os":"Windows 11","match_score":85,"future_proof_score":80,"pros":["RTX 3050","144Hz display","DDR5"],"cons":["Short battery","Heavier","Runs warm"]},
    {"name":"Apple MacBook Air M2","brand":"Apple","category":"Premium","price":114900,"cpu":"Apple M2 (8-core)","ram":"8 GB Unified","storage":"256 GB SSD","gpu":"Apple GPU (8-core)","display":"13.6\" Liquid Retina","battery_life":"18 hrs","weight":"1.24 kg","os":"macOS Ventura","match_score":88,"future_proof_score":85,"pros":["Best battery","Silent design","Premium build"],"cons":["macOS only","256 GB base","Costly"]},
    {"name":"Lenovo Legion 5 Gen 7","brand":"Lenovo","category":"Gaming","price":119990,"cpu":"AMD Ryzen 5 6600H","ram":"16 GB DDR5","storage":"512 GB NVMe","gpu":"NVIDIA RTX 3060 (6 GB)","display":"15.6\" FHD IPS 165Hz","battery_life":"6 hrs","weight":"2.4 kg","os":"Windows 11","match_score":90,"future_proof_score":84,"pros":["RTX 3060","165Hz","Good value gaming"],"cons":["Heavy","Average battery"]},
    {"name":"HP Envy 15","brand":"HP","category":"Premium","price":134990,"cpu":"Intel Core i7-12700H","ram":"16 GB DDR5","storage":"1 TB NVMe","gpu":"NVIDIA RTX 3050 Ti (4 GB)","display":"15.6\" FHD OLED 120Hz","battery_life":"8 hrs","weight":"1.99 kg","os":"Windows 11","match_score":87,"future_proof_score":82,"pros":["OLED display","1 TB storage","Balanced GPU"],"cons":["Moderate GPU","Price"]},
    {"name":"ASUS ROG Strix G15","brand":"ASUS","category":"High-End Gaming","price":149990,"cpu":"AMD Ryzen 9 6900HX","ram":"16 GB DDR5","storage":"1 TB NVMe","gpu":"NVIDIA RTX 3070 Ti (8 GB)","display":"15.6\" QHD IPS 165Hz","battery_life":"4 hrs","weight":"2.3 kg","os":"Windows 11","match_score":93,"future_proof_score":88,"pros":["RTX 3070 Ti","QHD display","Ryzen 9"],"cons":["Poor battery","Very heavy","Runs hot"]},
    {"name":"Apple MacBook Pro 14\" M3","brand":"Apple","category":"Ultra Premium","price":194900,"cpu":"Apple M3 (8-core)","ram":"8 GB Unified","storage":"512 GB SSD","gpu":"Apple GPU (10-core)","display":"14.2\" Liquid Retina XDR","battery_life":"17 hrs","weight":"1.55 kg","os":"macOS Sonoma","match_score":96,"future_proof_score":92,"pros":["XDR display","M3 chip","Long battery"],"cons":["macOS only","Very expensive","Limited RAM"]},
]

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
html, body, [data-testid="stAppViewContainer"], .stApp { font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif !important; }
.stApp p, .stApp li, .stApp label, .stApp button, .stApp input, .stApp select, .stApp textarea { font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif !important; }
* { box-sizing:border-box; }
.material-icons,.material-symbols-outlined,.material-symbols-rounded,.material-symbols-sharp { font-family:'Material Symbols Rounded','Material Symbols Outlined','Material Icons' !important; font-weight:normal !important; font-style:normal !important; letter-spacing:normal !important; text-transform:none !important; }
[data-testid="stDeployButton"],[data-testid="stToolbar"],#MainMenu,footer { display:none !important; visibility:hidden !important; }
[data-testid="stHeader"] { background:transparent !important; }
.stApp { background:#F8FAFC; min-height:100vh; }
.main .block-container { background:transparent; padding:1.5rem 2.5rem 3rem; }
[data-testid="stSidebar"] { background:#0F172A !important; border-right:none; box-shadow:4px 0 24px rgba(15,23,42,0.15); min-width:19rem !important; width:19rem !important; visibility:visible !important; opacity:1 !important; transform:translateX(0) !important; z-index:999 !important; }
[data-testid="stSidebarCollapseButton"] { display:none !important; }
[data-testid="stSidebar"] * { color:#F0F9FF !important; }
[data-testid="stSidebar"] [data-testid="stExpander"] * { color:#1E293B !important; -webkit-text-fill-color:#1E293B !important; }
[data-testid="stSidebar"] [data-testid="stExpander"] input { color:#ffffff !important; -webkit-text-fill-color:#ffffff !important; }
[data-testid="stSidebar"] strong { color:#fff !important; }
a[data-testid="stSidebarNavLink"] {
    transition: all 0.2s !important;
    border-radius: 8px !important;
    text-decoration: none !important;
}
a[data-testid="stSidebarNavLink"] p,
a[data-testid="stSidebarNavLink"] span {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
    font-size: 0.93rem !important;
    font-weight: 600 !important;
}
a[data-testid="stSidebarNavLink"]:hover {
    background: rgba(255, 255, 255, 0.08) !important;
}
a[data-testid="stSidebarNavLink"]:hover p,
a[data-testid="stSidebarNavLink"]:hover span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
/* Active/Selected page link in sidebar */
a[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(255, 255, 255, 0.16) !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] p,
a[data-testid="stSidebarNavLink"][aria-current="page"] span,
a[data-testid="stSidebarNavLink"][aria-current="page"] div {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-weight: 800 !important;
}
.stApp p { color:#475569; }
.stApp li { color:#475569; }
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp h6 { color:#0F172A !important; }
.stApp strong { color:#0F172A !important; }
.stButton button { background:#2563EB !important; color:#fff !important; border:none !important; border-radius:10px !important; font-weight:700 !important; box-shadow:0 4px 18px rgba(37,99,235,0.25) !important; transition:all 0.25s !important; }
.stButton button *, .stButton button p, .stButton button span, .stButton button div { color:#fff !important; -webkit-text-fill-color:#fff !important; font-weight:700 !important; }
.stButton button:hover { background:#1D4ED8 !important; transform:translateY(-2px) !important; }
[data-testid="stMetric"] { background:#fff; border:1px solid #E2E8F0; border-radius:12px; padding:1rem 1.2rem; box-shadow:0 2px 8px rgba(15,23,42,0.04); transition:all 0.2s; }
[data-testid="stMetric"]:hover { box-shadow:0 6px 24px rgba(15,23,42,0.08); transform:translateY(-2px); border-color:#CBD5E1; }
[data-testid="stMetricLabel"] { color:#2563EB !important; font-size:0.72rem !important; font-weight:700 !important; text-transform:uppercase !important; letter-spacing:0.08em !important; }
[data-testid="stMetricValue"] { color:#0F172A !important; font-weight:900 !important; }
.stProgress > div > div { background:#2563EB !important; border-radius:99px !important; }
.stProgress > div { background:#E2E8F0 !important; border-radius:99px !important; }
.stDataFrame { border-radius:12px; overflow:hidden; border:1px solid #E2E8F0; }
::-webkit-scrollbar { width:5px; } ::-webkit-scrollbar-track { background:#F8FAFC; }
::-webkit-scrollbar-thumb { background:#CBD5E1; border-radius:4px; }
::-webkit-scrollbar-thumb:hover { background:#94A3B8; }

.page-banner { background:linear-gradient(135deg,#0F172A 0%,#1E293B 100%); border-radius:16px; padding:1.75rem 2.5rem; margin-bottom:2rem; box-shadow:0 10px 30px rgba(15,23,42,0.15); display:flex; align-items:center; justify-content:space-between; }
.pb-label { font-size:0.68rem !important; font-weight:700 !important; color:rgba(255,255,255,0.6) !important; text-transform:uppercase; letter-spacing:0.18em; margin-bottom:0.4rem; }
.pb-title { font-size:1.7rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.03em; }
.pb-chip { background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.22); border-radius:8px; padding:0.5rem 1rem; text-align:center; min-width:90px; transition:all 0.2s; }
.pb-chip:hover { background:rgba(255,255,255,0.22); }
.pb-chip-k { font-size:0.6rem !important; font-weight:700 !important; color:rgba(255,255,255,0.6) !important; text-transform:uppercase; letter-spacing:0.1em; padding-top:2px; }
.pb-chip-v { font-size:0.9rem !important; font-weight:800 !important; color:#fff !important; margin-top:2px; }
.sec-eyebrow { font-size:0.68rem !important; font-weight:700 !important; letter-spacing:0.2em; text-transform:uppercase; color:#2563EB !important; display:flex; align-items:center; gap:0.5rem; margin-bottom:0.4rem; }
.sec-eyebrow::before { content:''; display:inline-block; width:18px; height:2px; background:#2563EB; border-radius:2px; }
.sec-heading { font-size:1.3rem !important; font-weight:800 !important; color:#0F172A !important; margin:0 0 1.25rem !important; letter-spacing:-0.02em; }
.spec-card { background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:1.5rem; box-shadow:0 2px 8px rgba(15,23,42,0.04); transition:all 0.2s; animation:fadeUp 0.45s ease both; }
.spec-card:hover { box-shadow:0 8px 24px rgba(15,23,42,0.08); border-color:#CBD5E1; }
.spec-row { display:flex; align-items:flex-start; padding:0.65rem 0.5rem; border-bottom:1px solid #F1F5F9; border-radius:6px; transition:background 0.15s; }
.spec-row:last-child { border-bottom:none; }
.spec-row:hover { background:#F8FAFC; }
.spec-key { min-width:180px; font-size:0.72rem !important; font-weight:700 !important; color:#2563EB !important; text-transform:uppercase; letter-spacing:0.08em; padding-top:2px; }
.spec-val { font-size:0.88rem !important; color:#0F172A !important; font-weight:600 !important; line-height:1.45; }
.featured-card { background:linear-gradient(145deg,#0F172A,#1E293B); border-radius:16px; padding:2rem; box-shadow:0 10px 40px rgba(15,23,42,0.15); position:relative; overflow:hidden; animation:fadeUp 0.5s ease both; }
.featured-card::before { content:''; position:absolute; top:-60px; right:-60px; width:200px; height:200px; border:2px solid rgba(255,255,255,0.07); border-radius:50%; }
.stApp .featured-card *, .stApp .featured-card span, .stApp .featured-card div { color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 700 !important; }
.stApp .featured-card .fc-price { color: #BAE6FD !important; -webkit-text-fill-color: #BAE6FD !important; }
.fc-eyebrow { font-size:0.62rem !important; font-weight:700 !important; color:rgba(255,255,255,0.55) !important; text-transform:uppercase; letter-spacing:0.2em; margin-bottom:0.5rem; }
.fc-name   { font-size:1.1rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.02em; line-height:1.2; }
.fc-brand  { font-size:0.7rem !important; color:rgba(255,255,255,0.55) !important; margin-top:0.25rem; }
.fc-price  { font-size:1.9rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.03em; margin:0.7rem 0; }
.fc-spec   { display:flex; gap:0.45rem; margin:0.28rem 0; align-items:flex-start; }
.fc-spec-icon { font-size:0.78rem; color:rgba(255,255,255,0.55) !important; margin-top:1px; flex-shrink:0; }
.fc-spec-text { font-size:0.76rem !important; color:rgba(255,255,255,0.82) !important; line-height:1.4; }
.fc-score { display:inline-flex; align-items:center; gap:0.5rem; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.22); border-radius:8px; padding:0.4rem 0.9rem; margin-top:0.75rem; }
.fc-score-num { font-size:1.1rem !important; font-weight:900 !important; color:#fff !important; }
.fc-score-lbl { font-size:0.65rem !important; color:rgba(255,255,255,0.6) !important; font-weight:600 !important; text-transform:uppercase; letter-spacing:0.08em; }
.laptop-card { background:#fff; border:1px solid #E2E8F0; border-radius:14px; padding:1.3rem; height:100%; transition:all 0.25s; box-shadow:0 2px 8px rgba(15,23,42,0.04); position:relative; overflow:hidden; animation:fadeUp 0.5s ease both; }
.laptop-card::before { content:''; position:absolute; top:0; left:0; right:0; height:3px; background:linear-gradient(90deg,#2563EB,#6366F1); transform:scaleX(0); transform-origin:left; transition:transform 0.3s; }
.laptop-card:hover { box-shadow:0 10px 32px rgba(15,23,42,0.08); transform:translateY(-4px); border-color:#CBD5E1; }
.laptop-card:hover::before { transform:scaleX(1); }
.lc-brand { font-size:0.6rem !important; font-weight:700 !important; color:#2563EB !important; text-transform:uppercase; letter-spacing:0.14em; margin-bottom:0.25rem; }
.lc-name  { font-size:0.88rem !important; font-weight:800 !important; color:#0F172A !important; line-height:1.25; margin-bottom:0.5rem; letter-spacing:-0.01em; }
.lc-price { font-size:1.3rem !important; font-weight:900 !important; color:#2563EB !important; letter-spacing:-0.02em; margin-bottom:0.6rem; }
.lc-divider { height:1px; background:#F1F5F9; margin:0.6rem 0; }
.lc-spec  { display:flex; gap:0.4rem; margin:0.25rem 0; align-items:flex-start; }
.stApp .lc-si    { font-size:0.75rem; color:#2563EB !important; -webkit-text-fill-color: #2563EB !important; margin-top:1px; flex-shrink:0; }
.stApp .lc-st    { font-size:0.75rem !important; color:#475569 !important; -webkit-text-fill-color: #475569 !important; font-weight: 600 !important; line-height:1.4; }
.lc-score { background:#F1F5F9; border:1px solid #E2E8F0; border-radius:6px; padding:0.22rem 0.65rem; font-size:0.73rem !important; font-weight:700 !important; color:#2563EB !important; display:inline-block; margin-top:0.6rem; }
.pro-head { font-size:0.6rem !important; font-weight:800 !important; text-transform:uppercase; letter-spacing:0.1em; margin:0.7rem 0 0.25rem; }
.pro-head-p { color:#16A34A !important; }
.pro-head-c { color:#DC2626 !important; }
.pro-item   { font-size:0.74rem !important; color:#475569 !important; margin:0.12rem 0; }
.reasoning-box { background:#fff; border:1px solid #E2E8F0; border-left:4px solid #2563EB; border-radius:0 12px 12px 0; padding:1.25rem 1.5rem; font-size:0.9rem !important; color:#475569 !important; line-height:1.8; animation:fadeUp 0.5s ease both; }
.page-footer { text-align:center; padding:2rem 0 0.5rem; border-top:2px solid #E2E8F0; margin-top:2rem; font-size:0.76rem !important; color:#94A3B8 !important; }
@keyframes fadeUp { from{opacity:0;transform:translateY(14px);} to{opacity:1;transform:translateY(0);} }
</style>"""

st.markdown(CSS, unsafe_allow_html=True)
st.markdown(get_theme_css(), unsafe_allow_html=True)

# Dynamic Theme selector (positioned fixed via CSS)
current_theme = st.session_state.get("theme_mode", "Light")
theme_toggle = st.toggle("🌙 " + t("dark_mode", "Dark Mode"), value=(current_theme == "Dark"), key="theme_toggle")
new_theme = "Dark" if theme_toggle else "Light"
if new_theme != current_theme:
    st.session_state["theme_mode"] = new_theme
    st.rerun()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""<div style="padding:1.5rem 0 1.25rem;border-bottom:1px solid rgba(255,255,255,0.15);margin-bottom:1.25rem;">
    <div style="display:flex;align-items:center;gap:0.8rem;">
    <div style="font-size:1.8rem;width:44px;height:44px;background:rgba(255,255,255,0.15);border-radius:12px;display:flex;align-items:center;justify-content:center;">💻</div>
    <div><div style="font-size:1rem;font-weight:800;color:#fff !important;letter-spacing:-0.02em;">{t("nav_title", "Device Advisor")}</div>
    <div style="font-size:0.68rem;color:#93C5FD !important;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;">{t("nav_subtitle", "AI · Gemini")}</div></div>
    </div></div>""", unsafe_allow_html=True)
    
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

# ── Guard ─────────────────────────────────────────────────────────────────────
if not st.session_state.get("analyzed"):
    st.markdown(f"""<div class="page-banner"><div><div class="pb-label">{t("recommendations", "Recommendations")}</div><div class="pb-title">{t("recs_page_title", "Your Device Picks")}</div></div></div>""", unsafe_allow_html=True)
    st.info(t("recs_guard_info", "👈 Please complete your career profile on the **Home** page first, then click **Generate Recommendations**."))
    st.stop()

analysis       = st.session_state["analysis"]
devices        = st.session_state.get("devices") or MOCK_DEVICES
career_role    = st.session_state.get("career_role","")
budget         = st.session_state.get("budget", 75000)
usage_duration = st.session_state.get("usage_duration","2 Years")
future_score   = analysis.get("future_proof_score", 78)

# Filter devices by budget — allow slightly wider range to get 6-7 options
devices = [d for d in devices if d["price"] <= budget * 1.2] or MOCK_DEVICES[:7]
devices_sorted = sorted(devices, key=lambda d: d.get("match_score",0), reverse=True)

# ── Page Banner ───────────────────────────────────────────────────────────────
disp_role = t(f"role_{career_role}", career_role)
disp_duration = t(f"dur_{usage_duration}", usage_duration)

chips_html = "".join([
    f'<div class="pb-chip"><div class="pb-chip-k">{k}</div><div class="pb-chip-v">{v}</div></div>'
    for k,v in [(t("summary_role", "Role"), disp_role), (t("summary_budget", "Budget"), fmt_inr(budget)), (t("summary_duration", "Duration"), disp_duration), (t("future_proof_score", "Score"), f"{future_score}/100")]
])
st.markdown(f"""<div class="page-banner">
<div><div class="pb-label">{t("recs_banner_label", "AI Analysis Complete")}</div><div class="pb-title">{t("recs_banner_title", "💻 Your Recommendations")}</div></div>
<div style="display:flex;gap:0.8rem;flex-wrap:wrap;">{chips_html}</div>
</div>""", unsafe_allow_html=True)

# ── Section A — Recommended Specs ─────────────────────────────────────────────
st.markdown(f'<div class="sec-heading">{t("recs_sec_a_title", "🧠 Recommended Specifications")}</div>', unsafe_allow_html=True)

sp_col, reason_col = st.columns([3, 2], gap="large")
with sp_col:
    ICONS = {"Processor (CPU)":"⬡","Memory (RAM)":"▣","Storage":"▤","Graphics (GPU)":"◈",
             "Display":"▭","Battery":"⊟","Weight":"⊙","Operating System":"⊞"}
    KEY_MAP = {
        "Processor (CPU)": t("CPU", "Processor (CPU)"),
        "Memory (RAM)": t("RAM", "Memory (RAM)"),
        "Storage": t("Storage", "Storage"),
        "Graphics (GPU)": t("GPU", "Graphics (GPU)"),
        "Display": t("Display", "Display"),
        "Battery": t("Battery", "Battery"),
        "Weight": t("Weight", "Weight"),
        "Operating System": t("OS", "Operating System")
    }
    specs = analysis.get("recommended_specs", {})
    if specs:
        rows_html = "".join(
            f'<div class="spec-row"><span class="spec-key">{ICONS.get(key,"·")} {KEY_MAP.get(key, t(key, key))}</span><span class="spec-val">{translate_text(str(val))}</span></div>'
            for key, val in specs.items()
        )
        st.markdown(f'<div class="spec-card">{rows_html}</div>', unsafe_allow_html=True)

with reason_col:
    st.markdown(f"""<div class="reasoning-box">
    <div style="font-size:0.68rem;font-weight:700;color:#3B82F6 !important;text-transform:uppercase;letter-spacing:0.12em;margin-bottom:0.6rem;">{t("recs_ai_reasoning", "🤖 AI Reasoning")}</div>
    {translate_text(analysis.get("reasoning", t("recs_no_reasoning", "No reasoning available.")))}
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""<div class="future-score-box">
    <div class="fs-box-title">{t("recs_future_proof_lbl", "📈 Future-Proof Score")}</div>
    <div class="fs-box-value">{future_score}<span class="fs-box-max">/100</span></div>
    </div>""", unsafe_allow_html=True)
    st.progress(future_score / 100)
    
    status_text = t("recs_fp_excellent", "🟢 Excellent — Highly future-proof") if future_score >= 80 else t("recs_fp_good", "🟡 Good — Solid for next few years") if future_score >= 60 else t("recs_fp_moderate", "🔴 Moderate — Consider upgrading soon")
    st.markdown(f"""<div style="text-align:center;font-size:0.8rem;color:{'#16A34A' if future_score>=80 else '#F59E0B' if future_score>=60 else '#DC2626'} !important;font-weight:700;">
    {status_text}
    </div>""", unsafe_allow_html=True)

# ── Section B — Best Match ────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("recs_sec_b_title", "🔥 Best Match For You")}</div>', unsafe_allow_html=True)

best = devices_sorted[0] if devices_sorted else MOCK_DEVICES[4]
rest = devices_sorted[1:7] if len(devices_sorted) > 1 else MOCK_DEVICES[1:7]

bm_col, details_col = st.columns([2, 3], gap="large")
with bm_col:
    pros_h = "".join(f'<div class="pro-item">✅ {translate_text(p)}</div>' for p in best.get("pros",[])[:3])
    cons_h = "".join(f'<div class="pro-item">⚠️ {translate_text(c)}</div>' for c in best.get("cons",[])[:2])
    st.markdown(f"""<div class="featured-card">
    <div class="fc-eyebrow">{t("recs_top_pick", "🏆 Top Recommended Pick")}</div>
    <div class="fc-name">{best["name"]}</div>
    <div class="fc-brand">{best["brand"]} · {t(best.get("category",""), best.get("category",""))}</div>
    <div class="fc-price">{fmt_inr(best["price"])}</div>
    <div style="height:1px;background:rgba(255,255,255,0.15);margin:0.7rem 0;"></div>
    <div class="fc-spec"><span class="fc-spec-icon">⬡</span><span class="fc-spec-text">{translate_text(best["cpu"])}</span></div>
    <div class="fc-spec"><span class="fc-spec-icon">▣</span><span class="fc-spec-text">{translate_text(best["ram"])}</span></div>
    <div class="fc-spec"><span class="fc-spec-icon">◈</span><span class="fc-spec-text">{translate_text(best["gpu"])}</span></div>
    <div class="fc-spec"><span class="fc-spec-icon">▭</span><span class="fc-spec-text">{translate_text(best["display"])}</span></div>
    <div class="fc-spec"><span class="fc-spec-icon">⊟</span><span class="fc-spec-text">{translate_text(best["battery_life"])}</span></div>
    <div class="fc-score"><span class="fc-score-num">{best.get("match_score",0)}</span><span class="fc-score-lbl">/100 {t("recs_match_score", "Match")}</span></div>
    </div>""", unsafe_allow_html=True)

with details_col:
    st.markdown(f"""<div class="why-laptop-box">
    <div class="wl-box-title">{t("recs_why_laptop", "Why This Laptop?")}</div>
    {pros_h}
    <div style="margin-top:0.8rem;"></div>
    {cons_h}
    </div>""", unsafe_allow_html=True)
    m1,m2,m3 = st.columns(3)
    m1.metric(t("recs_match_score", "Match Score"),    f"{best.get('match_score',0)}/100")
    m2.metric(t("recs_future_proof", "Future-Proof"),   f"{best.get('future_proof_score',0)}/100")
    m3.metric(t("recs_price", "Price"),          fmt_inr(best["price"]))

# ── Section C — Top Devices ────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("recs_sec_c_title", "💻 Top Recommended Devices")}</div>', unsafe_allow_html=True)

# Show up to 6 devices in 2 rows of 3
devices_to_show = rest[:6]
for row_start in range(0, len(devices_to_show), 3):
    row_devices = devices_to_show[row_start:row_start+3]
    cols = st.columns(3, gap="medium")
    for i, (col, d) in enumerate(zip(cols, row_devices)):
        global_i = row_start + i
        pros_h = "".join(f'<div class="pro-item">✅ {translate_text(p)}</div>' for p in d.get("pros",[])[:2])
        cons_h = "".join(f'<div class="pro-item">⚠️ {translate_text(c)}</div>' for c in d.get("cons",[])[:1])
        col.markdown(f"""<div class="laptop-card" style="animation-delay:{global_i*0.08}s;">
    <div class="lc-brand">{d["brand"]} · {t(d.get("category",""), d.get("category",""))}</div>
    <div class="lc-name">{d["name"]}</div>
    <div class="lc-price">{fmt_inr(d["price"])}</div>
    <div class="lc-divider"></div>
    <div class="lc-spec"><span class="lc-si">⬡</span><span class="lc-st">{translate_text(d["cpu"])}</span></div>
    <div class="lc-spec"><span class="lc-si">▣</span><span class="lc-st">{translate_text(d["ram"])}</span></div>
    <div class="lc-spec"><span class="lc-si">◈</span><span class="lc-st">{translate_text(d["gpu"])}</span></div>
    <div class="lc-spec"><span class="lc-si">▭</span><span class="lc-st">{translate_text(d["display"])}</span></div>
    <div class="lc-spec"><span class="lc-si">⊟</span><span class="lc-st">{translate_text(d["battery_life"])}</span></div>
    <div class="lc-score">{t("recs_match_score", "Match")}: {d.get("match_score",0)}/100 &nbsp;|&nbsp; {t("recs_future_proof", "Future-Proof")}: {d.get("future_proof_score",0)}/100</div>
    <div class="pro-head pro-head-p">{t("recs_advantages", "Advantages")}</div>{pros_h}
    <div class="pro-head pro-head-c">{t("recs_limitations", "Limitations")}</div>{cons_h}
    </div>""", unsafe_allow_html=True)
    if row_start + 3 < len(devices_to_show):
        st.markdown("<br>", unsafe_allow_html=True)

# ── CTA ───────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
_, cta, _ = st.columns([1, 2, 1])
with cta:
    if st.button(t("recs_btn_compare", "⚔️  Compare These Devices"), use_container_width=True):
        st.switch_page("pages/comparison.py")

st.markdown("""<style>.stButton button,.stButton button *,.stButton button p,.stButton button span,.stButton button div{color:#fff !important;-webkit-text-fill-color:#fff !important;}</style>""", unsafe_allow_html=True)
st.markdown(f'<br><div class="page-footer">{t("recs_footer", "Career Device Advisor AI · Recommendations · Hackathon 2025")}</div>', unsafe_allow_html=True)
