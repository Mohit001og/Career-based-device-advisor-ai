"""Comparison Page — Career Device Advisor AI"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

if "language" not in st.session_state:
    st.session_state["language"] = "English"

from utils.translations import t

st.set_page_config(page_title="Compare Devices | Device Advisor AI", page_icon="⚔️",
                   layout="wide", initial_sidebar_state="expanded",
                   menu_items={"Get Help":None,"Report a bug":None,"About":None})

def fmt_inr(n):
    s=str(int(n)); last3=s[-3:]; rest=s[:-3]; parts=[]
    while len(rest)>2: parts.insert(0,rest[-2:]); rest=rest[:-2]
    if rest: parts.insert(0,rest)
    return "₹"+(",".join(parts)+","+last3 if parts else last3)

ALL_DEVICES = [
    {"name":"Lenovo IdeaPad Slim 3","brand":"Lenovo","category":"Budget","price":37990,"cpu":"AMD Ryzen 5 5500U","ram":"8 GB DDR4","storage":"512 GB SSD","gpu":"AMD Radeon","display":"15.6\" FHD IPS","battery_life":"8 hrs","weight":"1.65 kg","os":"Windows 11","match_score":72,"future_proof_score":65},
    {"name":"ASUS VivoBook 15 OLED","brand":"ASUS","category":"Value","price":49990,"cpu":"Intel i5-1235U","ram":"8 GB DDR4","storage":"512 GB NVMe","gpu":"Intel Iris Xe","display":"15.6\" FHD OLED","battery_life":"7 hrs","weight":"1.8 kg","os":"Windows 11","match_score":75,"future_proof_score":70},
    {"name":"HP Pavilion 15","brand":"HP","category":"Mid-Range","price":64990,"cpu":"Intel i5-12500H","ram":"16 GB DDR4","storage":"512 GB NVMe","gpu":"NVIDIA MX550 (2GB)","display":"15.6\" FHD 144Hz","battery_life":"7 hrs","weight":"2.04 kg","os":"Windows 11","match_score":80,"future_proof_score":74},
    {"name":"Dell Inspiron 15 5000","brand":"Dell","category":"Mid-Range","price":72990,"cpu":"Intel i7-1255U","ram":"16 GB DDR4","storage":"1 TB SSD","gpu":"Intel Iris Xe","display":"15.6\" FHD IPS","battery_life":"9 hrs","weight":"1.76 kg","os":"Windows 11","match_score":82,"future_proof_score":76},
    {"name":"ASUS TUF Gaming F15","brand":"ASUS","category":"Gaming","price":89990,"cpu":"Intel i5-12500H","ram":"16 GB DDR5","storage":"512 GB NVMe","gpu":"NVIDIA RTX 3050 (4GB)","display":"15.6\" FHD 144Hz","battery_life":"5 hrs","weight":"2.2 kg","os":"Windows 11","match_score":85,"future_proof_score":80},
    {"name":"Apple MacBook Air M2","brand":"Apple","category":"Premium","price":114900,"cpu":"Apple M2 (8-core)","ram":"8 GB Unified","storage":"256 GB SSD","gpu":"Apple GPU (8-core)","display":"13.6\" Liquid Retina","battery_life":"18 hrs","weight":"1.24 kg","os":"macOS Ventura","match_score":88,"future_proof_score":85},
    {"name":"Lenovo Legion 5 Gen 7","brand":"Lenovo","category":"Gaming","price":119990,"cpu":"AMD Ryzen 5 6600H","ram":"16 GB DDR5","storage":"512 GB NVMe","gpu":"NVIDIA RTX 3060 (6GB)","display":"15.6\" FHD 165Hz","battery_life":"6 hrs","weight":"2.4 kg","os":"Windows 11","match_score":90,"future_proof_score":84},
    {"name":"HP Envy 15","brand":"HP","category":"Premium","price":134990,"cpu":"Intel i7-12700H","ram":"16 GB DDR5","storage":"1 TB NVMe","gpu":"NVIDIA RTX 3050 Ti (4GB)","display":"15.6\" OLED 120Hz","battery_life":"8 hrs","weight":"1.99 kg","os":"Windows 11","match_score":87,"future_proof_score":82},
    {"name":"ASUS ROG Strix G15","brand":"ASUS","category":"High-End Gaming","price":149990,"cpu":"AMD Ryzen 9 6900HX","ram":"16 GB DDR5","storage":"1 TB NVMe","gpu":"NVIDIA RTX 3070 Ti (8GB)","display":"15.6\" QHD 165Hz","battery_life":"4 hrs","weight":"2.3 kg","os":"Windows 11","match_score":93,"future_proof_score":88},
    {"name":"Apple MacBook Pro 14\" M3","brand":"Apple","category":"Ultra Premium","price":194900,"cpu":"Apple M3 (8-core)","ram":"8 GB Unified","storage":"512 GB SSD","gpu":"Apple GPU (10-core)","display":"14.2\" Retina XDR","battery_life":"17 hrs","weight":"1.55 kg","os":"macOS Sonoma","match_score":96,"future_proof_score":92},
]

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
label { color:#0F172A !important; font-weight:700 !important; font-size:0.9rem !important; }
.stButton button { background:#2563EB !important; color:#fff !important; border:none !important; border-radius:10px !important; font-weight:700 !important; box-shadow:0 4px 18px rgba(37,99,235,0.25) !important; transition:all 0.25s !important; }
.stButton button *, .stButton button p, .stButton button span, .stButton button div { color:#fff !important; -webkit-text-fill-color:#fff !important; font-weight:700 !important; }
.stButton button:hover { background:#1D4ED8 !important; transform:translateY(-2px) !important; }
div[data-baseweb="select"] > div { background:#fff !important; border-color:#E2E8F0 !important; border-radius:10px !important; min-height:48px !important; }
div[data-baseweb="select"] > div:hover { border-color:#94A3B8 !important; }
[data-testid="stMetric"] { background:#fff; border:1px solid #E2E8F0; border-radius:12px; padding:1rem 1.2rem; box-shadow:0 2px 8px rgba(15,23,42,0.04); transition:all 0.2s; }
[data-testid="stMetric"]:hover { box-shadow:0 6px 24px rgba(15,23,42,0.08); transform:translateY(-2px); border-color:#CBD5E1; }
[data-testid="stMetricLabel"] { color:#2563EB !important; font-size:0.72rem !important; font-weight:700 !important; text-transform:uppercase !important; letter-spacing:0.08em !important; }
[data-testid="stMetricValue"] { color:#0F172A !important; font-weight:900 !important; }
.stProgress > div > div { background:#2563EB !important; border-radius:99px !important; }
.stProgress > div { background:#E2E8F0 !important; border-radius:99px !important; }
::-webkit-scrollbar { width:5px; } ::-webkit-scrollbar-track { background:#EFF6FF; }
::-webkit-scrollbar-thumb { background:#93C5FD; border-radius:4px; }
::-webkit-scrollbar-thumb:hover { background:#3B82F6; }

.page-banner { background:linear-gradient(135deg,#0F172A 0%,#1E293B 100%); border-radius:14px; padding:2rem 2.5rem; margin-bottom:2rem; box-shadow:0 10px 30px rgba(15,23,42,0.15); }
.pb-label { font-size:0.68rem !important; font-weight:800 !important; color:#CBD5E1 !important; text-transform:uppercase; letter-spacing:0.18em; margin-bottom:0.4rem; }
.pb-title { font-size:1.7rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.03em; }
.pb-sub { font-size:0.88rem !important; color:#94A3B8 !important; margin-top:0.3rem; }
.sec-eyebrow { font-size:0.68rem !important; font-weight:800 !important; letter-spacing:0.2em; text-transform:uppercase; color:#2563EB !important; display:flex; align-items:center; gap:0.5rem; margin-bottom:0.4rem; }
.sec-eyebrow::before { content:''; display:inline-block; width:18px; height:2px; background:#2563EB; border-radius:2px; }
.sec-heading { font-size:1.3rem !important; font-weight:800 !important; color:#0F172A !important; margin:0 0 1.25rem !important; letter-spacing:-0.02em; }
.vs-badge { width:48px; height:48px; background:#2563EB; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:0.9rem !important; font-weight:900 !important; color:#fff !important; -webkit-text-fill-color:#fff !important; box-shadow:0 8px 20px rgba(37,99,235,0.28); }
.dev-hdr-a { background:#0F172A; border-radius:12px; padding:1.4rem; text-align:center; box-shadow:0 8px 24px rgba(15,23,42,0.15); transition:all 0.25s; }
.dev-hdr-b { background:#fff; border:1px solid #E2E8F0; border-radius:12px; padding:1.4rem; text-align:center; box-shadow:0 4px 16px rgba(15,23,42,0.04); transition:all 0.25s; }
.dev-hdr-a:hover, .dev-hdr-b:hover { transform:translateY(-3px); }
.dh-brand-a { font-size:0.65rem !important; font-weight:800 !important; color:#CBD5E1 !important; text-transform:uppercase; letter-spacing:0.14em; margin-bottom:0.25rem; }
.dh-name-a { font-size:0.9rem !important; font-weight:800 !important; color:#fff !important; line-height:1.2; }
.dh-price-a { font-size:1.5rem !important; font-weight:900 !important; color:#BAE6FD !important; letter-spacing:-0.02em; margin-top:0.4rem; }
.dh-brand-b { font-size:0.65rem !important; font-weight:800 !important; color:#2563EB !important; text-transform:uppercase; letter-spacing:0.14em; margin-bottom:0.25rem; }
.dh-name-b { font-size:0.9rem !important; font-weight:800 !important; color:#0F172A !important; line-height:1.2; }
.dh-price-b { font-size:1.5rem !important; font-weight:900 !important; color:#2563EB !important; letter-spacing:-0.02em; margin-top:0.4rem; }
.cmp-row { display:flex; align-items:center; gap:0.5rem; margin:3px 0; }
.cmp-a, .cmp-b { flex:2; padding:0.6rem 0.85rem; text-align:center; border-radius:8px; font-size:0.84rem !important; transition:all 0.15s; }
.cmp-win-a { background:#2563EB; color:#fff !important; font-weight:700 !important; }
.cmp-win-b { background:#1D4ED8; color:#fff !important; font-weight:700 !important; }
.cmp-lose { background:#F8FAFC; color:#64748B !important; font-size:0.8rem !important; }
.cmp-neutral { background:#F1F5F9; color:#334155 !important; border:1px solid #E2E8F0; }
.cmp-lbl { flex:1; text-align:center; font-size:0.62rem !important; font-weight:800 !important; color:#2563EB !important; text-transform:uppercase; letter-spacing:0.1em; padding-top:0.6rem; }
.winner-card { background:#0F172A; border-radius:14px; padding:2.5rem; text-align:center; box-shadow:0 12px 30px rgba(15,23,42,0.15); position:relative; overflow:hidden; animation:fadeUp 0.5s ease both; }
.winner-card::before { content:''; position:absolute; top:-60px; right:-60px; width:200px; height:200px; border:2px solid rgba(255,255,255,0.07); border-radius:50%; }
.stApp .winner-card *, .stApp .winner-card span, .stApp .winner-card div { color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 700 !important; }
.stApp .winner-card .wc-price { color: #BAE6FD !important; -webkit-text-fill-color: #BAE6FD !important; }
.wc-eyebrow { font-size:0.65rem !important; font-weight:800 !important; color:#CBD5E1 !important; text-transform:uppercase; letter-spacing:0.2em; margin-bottom:0.5rem; }
.wc-trophy { font-size:3rem; margin-bottom:0.5rem; display:block; }
.wc-name { font-size:1.5rem !important; font-weight:800 !important; color:#fff !important; letter-spacing:-0.02em; line-height:1.15; }
.wc-brand { font-size:0.78rem !important; color:#94A3B8 !important; margin-top:0.25rem; }
.wc-price { font-size:1.2rem !important; font-weight:800 !important; color:#BAE6FD !important; margin:0.6rem 0; }
.wc-reason { font-size:0.84rem !important; color:#E0F2FE !important; line-height:1.65; max-width:380px; margin:0 auto; }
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

# ── Page Banner ───────────────────────────────────────────────────────────────
st.markdown(f"""<div class="page-banner">
<div class="pb-label">{t("comp_banner_label", "Data-Driven Analysis")}</div>
<div class="pb-title">{t("comp_banner_title", "⚔️ Device Comparison")}</div>
<div class="pb-sub">{t("comp_banner_sub", "Select two laptops for a head-to-head breakdown with a winner verdict.")}</div>
</div>""", unsafe_allow_html=True)

# ── Device Selection ──────────────────────────────────────────────────────────
rec_devs   = st.session_state.get("devices", [])
rec_names  = {d["name"] for d in rec_devs}
all_devs   = rec_devs + [d for d in ALL_DEVICES if d["name"] not in rec_names]
dev_names  = [d["name"] for d in all_devs]

def get_dev(name):
    for d in all_devs:
        if d["name"] == name: return d
    return None

st.markdown(f'<div class="sec-eyebrow">{t("comp_step1", "Step 01")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("comp_select_title", "Select Laptops to Compare")}</div>', unsafe_allow_html=True)

s1, vs_c, s2 = st.columns([5, 1, 5])
with s1: a_name = st.selectbox(t("comp_laptop_a", "🔵 Laptop A"), dev_names, index=0, key="dev_a")
with vs_c: st.markdown('<div style="display:flex;align-items:center;justify-content:center;height:100%;padding-top:1.8rem;"><div class="vs-badge">VS</div></div>', unsafe_allow_html=True)
with s2: b_name = st.selectbox(t("comp_laptop_b", "⚪ Laptop B"), dev_names, index=min(4,len(dev_names)-1), key="dev_b")

dev_a, dev_b = get_dev(a_name), get_dev(b_name)
if a_name == b_name: st.warning(t("comp_warning_diff", "⚠️ Please select two different devices.")); st.stop()
if not dev_a or not dev_b: st.error(t("comp_error_unavail", "Device data unavailable.")); st.stop()

# ── Device Headers ─────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
h1, hm, h2 = st.columns([5, 1, 5])
with h1:
    st.markdown(f"""<div class="dev-hdr-a">
    <div class="dh-brand-a">{dev_a["brand"]} · {t(dev_a.get("category",""), dev_a.get("category",""))}</div>
    <div class="dh-name-a">{dev_a["name"]}</div>
    <div class="dh-price-a">{fmt_inr(dev_a["price"])}</div>
    </div>""", unsafe_allow_html=True)
with hm:
    st.markdown('<div style="display:flex;align-items:center;justify-content:center;height:130px;"><div class="vs-badge">VS</div></div>', unsafe_allow_html=True)
with h2:
    st.markdown(f"""<div class="dev-hdr-b">
    <div class="dh-brand-b">{dev_b["brand"]} · {t(dev_b.get("category",""), dev_b.get("category",""))}</div>
    <div class="dh-name-b">{dev_b["name"]}</div>
    <div class="dh-price-b">{fmt_inr(dev_b["price"])}</div>
    </div>""", unsafe_allow_html=True)

# ── Comparison Table ───────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("comp_step2", "Step 02 — Head to Head")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("comp_table_title", "📊 Comparison Table")}</div>', unsafe_allow_html=True)

FIELDS = [(t("CPU", "CPU"),"cpu",None),(t("RAM", "RAM"),"ram",None),(t("Storage", "Storage"),"storage",None),
          (t("GPU", "GPU"),"gpu",None),(t("Display", "Display"),"display",None),(t("Battery", "Battery"),"battery_life",None),
          (t("Weight", "Weight"),"weight",True),(t("OS", "OS"),"os",None),(t("Price", "Price"),"price",True),
          (t("Match Score", "Match Score"),"match_score",False),(t("Future-Proof", "Future-Proof"),"future_proof_score",False)]

a_wins = b_wins = 0
for label, field, lib in FIELDS:
    va, vb = dev_a.get(field,"—"), dev_b.get(field,"—")
    ca = cb = "cmp-neutral"; ia = ib = ""
    if lib is not None:
        try:
            na=float(str(va).replace("₹","").replace(",","").split()[0])
            nb=float(str(vb).replace("₹","").replace(",","").split()[0])
            if na != nb:
                if (lib and na<nb) or (not lib and na>nb): ca,cb,ia="cmp-win-a","cmp-lose","✅ "; a_wins+=1
                else: ca,cb,ib="cmp-lose","cmp-win-b","✅ "; b_wins+=1
        except: pass
    da = fmt_inr(va) if field=="price" else t(str(va), str(va))
    db = fmt_inr(vb) if field=="price" else t(str(vb), str(vb))
    c1,cm,c2 = st.columns([5,1.2,5])
    with c1: st.markdown(f'<div class="cmp-a {ca}">{ia}{da}</div>', unsafe_allow_html=True)
    with cm: st.markdown(f'<div class="cmp-lbl">{label}</div>', unsafe_allow_html=True)
    with c2: st.markdown(f'<div class="cmp-b {cb}">{ib}{db}</div>', unsafe_allow_html=True)

# ── Tally ─────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
t1,t2,t3 = st.columns(3)
t1.metric(f"🔵 {dev_a['brand']} {t('comp_wins_label', 'Wins')}",  a_wins)
t2.metric(t("comp_categories", "📊 Categories Compared"), a_wins+b_wins)
t3.metric(f"⚪ {dev_b['brand']} {t('comp_wins_label', 'Wins')}",  b_wins)

# ── Charts ─────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("comp_step3", "Step 03 — Visual")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("comp_score_title", "📈 Score Comparison")}</div>', unsafe_allow_html=True)

DIMS = [t("dim_performance", "Performance"), t("dim_portability", "Portability"), t("Battery", "Battery"), t("Display", "Display"), t("dim_value", "Value"), t("Future-Proof", "Future-Proof")]
def est(d):
    sc=d.get("match_score",75); price=d.get("price",75000)
    try: wt=float(d.get("weight","2 kg").replace("kg","").strip()); port=max(20,100-int((wt-1.0)*40))
    except: port=60
    try: bt=int(d.get("battery_life","7 hrs").replace("hrs","").replace("hr","").strip()); bat=min(100,bt*6)
    except: bat=50
    disp=d.get("display","").lower()
    ds=95 if "oled" in disp or "xdr" in disp else 90 if "qhd" in disp else 80 if "144hz" in disp else 72
    val=max(30,100-int((price-30000)/2000))
    return [min(100,sc),port,bat,ds,val,d.get("future_proof_score",75)]

sa,sb=est(dev_a),est(dev_b)
rc, bc = st.columns(2, gap="large")
with rc:
    fig=go.Figure()
    fig.add_trace(go.Scatterpolar(r=sa+[sa[0]],theta=DIMS+[DIMS[0]],fill="toself",
        fillcolor="rgba(29,78,216,0.15)",line=dict(color="#1D4ED8",width=2.5),marker=dict(color="#1D4ED8",size=6),name=dev_a["name"][:22]))
    fig.add_trace(go.Scatterpolar(r=sb+[sb[0]],theta=DIMS+[DIMS[0]],fill="toself",
        fillcolor="rgba(59,130,246,0.08)",line=dict(color="#93C5FD",width=2,dash="dot"),marker=dict(color="#93C5FD",size=6),name=dev_b["name"][:22]))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True,range=[0,100],tickfont=dict(color="#94A3B8",size=8),gridcolor="#DBEAFE"),
        angularaxis=dict(tickfont=dict(color="#475569",size=10),gridcolor="#DBEAFE"),bgcolor="rgba(239,246,255,0.9)"),
        paper_bgcolor="rgba(0,0,0,0)",legend=dict(font=dict(color="#334155",size=10),bgcolor="rgba(255,255,255,0.9)",bordercolor="#BFDBFE",borderwidth=1),
        height=380,margin=dict(t=30,b=30,l=50,r=50),title=dict(text=t("comp_radar_title", "Capability Radar"),font=dict(color="#3B82F6",size=12,family="Inter")))
    st.plotly_chart(fig, use_container_width=True)
with bc:
    df_b=pd.DataFrame({"Dimension":DIMS*2,"Score":sa+sb,"Device":[dev_a["name"][:20]]*6+[dev_b["name"][:20]]*6})
    import plotly.express as px
    fig2=px.bar(df_b,x="Dimension",y="Score",color="Device",barmode="group",
        color_discrete_map={dev_a["name"][:20]:"#1D4ED8",dev_b["name"][:20]:"#93C5FD"},text="Score")
    fig2.update_traces(texttemplate="%{text}",textposition="outside",textfont=dict(size=9,color="#334155"),marker_line_width=0)
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="#F0F7FF",
        font=dict(color="#475569",family="Inter"),
        xaxis=dict(gridcolor="#DBEAFE",tickfont=dict(size=9,color="#475569"),linecolor="#BFDBFE"),
        yaxis=dict(range=[0,115],gridcolor="#DBEAFE",tickfont=dict(size=9),linecolor="#BFDBFE"),
        legend=dict(font=dict(color="#334155",size=10),bgcolor="rgba(255,255,255,0.9)",bordercolor="#BFDBFE",borderwidth=1,title=None),
        height=380,margin=dict(t=15,b=10),title=dict(text=t("comp_breakdown_title", "Score Breakdown"),font=dict(color="#3B82F6",size=12,family="Inter")))
    st.plotly_chart(fig2, use_container_width=True)

# ── Winner ────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="sec-eyebrow">{t("comp_step4", "Step 04 — Verdict")}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sec-heading">{t("comp_best_choice", "🏆 Best Overall Choice")}</div>', unsafe_allow_html=True)

ta,tb=sum(sa),sum(sb)
if ta>tb: w,l,ww,lw=dev_a,dev_b,a_wins,b_wins
elif tb>ta: w,l,ww,lw=dev_b,dev_a,b_wins,a_wins
else: w=None

if w:
    if st.session_state.get("language", "English").startswith("Hindi"):
        reason = f"{w['name']} कुल {ww + lw} श्रेणियों में से {ww} जीतता है और कुल मिलाकर {int(max(ta,tb)/(ta+tb)*100)}% अधिक स्कोर करता है। {fmt_inr(w['price'])} पर, यह आपकी आवश्यकताओं के लिए बेहतर प्रदर्शन प्रदान करता है।"
    elif st.session_state.get("language", "English").startswith("Telugu"):
        reason = f"{w['name']} మొత్తం {ww + lw} విభాగాలలో {ww} గెలుపొందింది మరియు మొత్తం మీద {int(max(ta,tb)/(ta+tb)*100)}% ఎక్కువ స్కోరు సాధించింది. {fmt_inr(w['price'])} వద్ద, ఇది మీ అవసరాలకు మెరుగైన పనితీరును అందిస్తుంది."
    else:
        reason = f"{w['name']} wins {ww} of {ww+lw} categories and scores {int(max(ta,tb)/(ta+tb)*100)}% higher overall. At {fmt_inr(w['price'])}, it delivers superior performance for your needs."

    st.markdown(f"""<div class="winner-card">
    <div class="wc-eyebrow">{t("comp_winner_title", "🏆 Winner · Best Overall Choice")}</div>
    <span class="wc-trophy">🥇</span>
    <div class="wc-name">{w["name"]}</div>
    <div class="wc-brand">{w["brand"]} · {w.get("category","")}</div>
    <div class="wc-price">{fmt_inr(w["price"])}</div>
    <div class="wc-reason">{reason}</div>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown(f"""<div style="background:#EFF6FF;border:2px solid #BFDBFE;border-radius:14px;padding:2rem;text-align:center;color:#1E3A8A !important;font-size:0.95rem;font-weight:600;">{t("comp_tie", "🤝 It's a tie — both devices are equally matched!")}</div>""", unsafe_allow_html=True)

_, cta, _ = st.columns([1,2,1])
with cta:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button(t("comp_btn_home", "🏠  Back to Home"), use_container_width=True): st.switch_page("app.py")

st.markdown("""<style>.stButton button,.stButton button *,.stButton button p,.stButton button span,.stButton button div{color:#fff !important;-webkit-text-fill-color:#fff !important;}</style>""", unsafe_allow_html=True)
st.markdown(f'<br><div class="page-footer">{t("comp_footer", "Career Device Advisor AI · Compare Devices · Hackathon 2025")}</div>', unsafe_allow_html=True)
