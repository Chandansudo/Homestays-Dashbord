# -*- coding: utf-8 -*-
"""
app.py
------
Main entry point for the India Homestay Dashboard (Streamlit).

Run with:
    streamlit run app.py
"""

import streamlit as st
import os
from datetime import date, timedelta

import db
from seed_data import SAMPLE_HOMESTAYS

# ---------------------------------------------------------------
# Page config
# ---------------------------------------------------------------
st.set_page_config(
    page_title="VanaVas 🌿 | Book Nature Homestays Across India",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Helper: Category Classification
def get_category_by_stay(name, description):
    name_l = name.lower()
    desc_l = description.lower() if description else ""
    if any(k in name_l or k in desc_l for k in ["beach", "lake", "water", "river", "backwater", "sea", "ocean", "houseboat", "island"]):
        return "🌊 Beach & Waterfront"
    elif any(k in name_l or k in desc_l for k in ["mountain", "himalayan", "cabin", "valley", "hills", "snow", "peak", "heights", "shimla", "manali", "coorg", "kashmir", "ladakh"]):
        return "🏔️ Mountains"
    elif any(k in name_l or k in desc_l for k in ["forest", "jungle", "tree", "wood", "woods", "wildlife", "green", "rainforest", "eco"]):
        return "🌲 Forest & Jungle"
    return "🏡 Heritage & Farm"


UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------------------------------------------------------
# Init DB
# ---------------------------------------------------------------
db.init_db()
db.seed_if_empty(SAMPLE_HOMESTAYS)

# ---------------------------------------------------------------
# THEME / CSS
# Palette: Deep Indigo #24316B, Marigold #F2A93C, Rani Pink #D9436B,
#          Warm Sand #FFF4E0, Deep Teal #0E5C56
# ---------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,800;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #FFF9F2 0%, #FFFDF8 100%);
}

/* Hero banner */
.hero-banner {
    background: linear-gradient(135deg, #211C4E 0%, #3B3480 50%, #D9436B 100%);
    padding: 2.8rem 3rem;
    border-radius: 24px;
    color: #FFF9EF;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 40px rgba(33, 28, 78, 0.16), inset 0 1px 0 rgba(255,255,255,0.25);
}
.hero-banner::before {
    content: "";
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(242,169,60,0.15) 0%, rgba(255,255,255,0) 70%);
    pointer-events: none;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-weight: 800;
    font-size: 2.6rem;
    margin-bottom: 0.4rem;
    letter-spacing: -0.5px;
    text-shadow: 0 2px 4px rgba(0,0,0,0.15);
}
.hero-sub {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.1rem;
    opacity: 0.92;
    font-weight: 400;
}

/* Section headers */
.section-header {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    font-size: 1.6rem;
    color: #211C4E;
    margin: 1.8rem 0 1.2rem 0;
    position: relative;
    display: inline-block;
}
.section-header::after {
    content: "";
    position: absolute;
    bottom: -6px;
    left: 0;
    width: 40px;
    height: 4px;
    background: linear-gradient(90deg, #F2A93C, #D9436B);
    border-radius: 2px;
}

/* Homestay card — fully uniform fixed-height layout */
.stay-card {
    background: #FFFFFF;
    border-radius: 24px;
    box-shadow: 0 10px 30px rgba(33, 28, 78, 0.06);
    border: 1px solid #F0E6D2;
    transition: all 0.35s cubic-bezier(0.25, 0.8, 0.25, 1);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    height: 420px;        /* fixed card height for uniformity */
    margin-bottom: 1.2rem;
}
.stay-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 22px 44px rgba(33, 28, 78, 0.14);
    border-color: #F2A93C;
}
/* Fixed-height image container */
.stay-card-img {
    width: 100%;
    height: 190px;
    object-fit: cover;
    display: block;
    border-radius: 0;
    transition: transform 0.5s ease;
    flex-shrink: 0;
}
.stay-card:hover .stay-card-img {
    transform: scale(1.05);
}
/* Body section fills remaining space */
.stay-card-body {
    padding: 14px 16px 0 16px;
    display: flex;
    flex-direction: column;
    flex: 1;
    overflow: hidden;
}
/* Footer pinned to bottom */
.stay-card-footer {
    padding: 0 16px 14px 16px;
    margin-top: auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-top: 1px solid #F5ECD8;
    padding-top: 10px;
}
.stay-price-badge {
    background: linear-gradient(135deg, #0E8C82, #0a6b63);
    color: #fff !important;
    font-weight: 800;
    font-size: 0.92rem;
    padding: 5px 12px;
    border-radius: 20px;
    font-family: 'Plus Jakarta Sans', sans-serif;
    white-space: nowrap;
}
.stay-rating-small {
    font-size: 0.78rem;
    color: #888;
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.stay-name {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    color: #211C4E;
    font-size: 1.2rem;
    margin: 0.6rem 0 0.2rem 0;
}
.stay-location {
    color: #D9436B;
    font-weight: 700;
    font-size: 0.88rem;
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.stay-price {
    color: #0E8C82;
    font-weight: 800;
    font-size: 1.15rem;
    margin-top: 0.4rem;
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.badge {
    display: inline-block;
    background: #FFF9EF;
    color: #211C4E;
    border-radius: 8px;
    padding: 4px 10px;
    font-size: 0.72rem;
    font-weight: 700;
    margin: 2px 4px 2px 0;
    border: 1px solid #EADFC8;
    box-shadow: 0 2px 5px rgba(0,0,0,0.02);
}
.stars {
    color: #F2A93C;
    font-weight: 800;
    font-size: 1.05rem;
}

/* Owner listing card & booking card */
.owner-card {
    background: #FFFFFF !important;
    color: #2A241C !important;
    border-radius: 20px;
    padding: 1.4rem 1.8rem;
    border-left: 6px solid #0E8C82;
    box-shadow: 0 8px 25px rgba(33, 28, 78, 0.06);
    margin-bottom: 1.2rem;
    border-top: 1px solid #EADFC8;
    border-right: 1px solid #EADFC8;
    border-bottom: 1px solid #EADFC8;
    transition: all 0.2s ease;
    font-size: 0.95rem;
    line-height: 1.7;
}
.owner-card:hover {
    box-shadow: 0 12px 30px rgba(33, 28, 78, 0.1);
}
.owner-card * {
    color: #2A241C !important;
}
.owner-card b {
    color: #211C4E !important;
    font-weight: 700;
}
.owner-card span.stars {
    color: #F2A93C !important;
}

/* KPI Card for Host Dashboard */
.kpi-card {
    background: #FFFFFF !important;
    border-radius: 20px;
    padding: 1.2rem 0.8rem;
    box-shadow: 0 10px 25px rgba(33, 28, 78, 0.05);
    border: 1px solid #F0E6D2;
    text-align: center;
    transition: all 0.3s ease;
    margin-bottom: 1.5rem;
    overflow: hidden;
}
.kpi-card:hover {
    border-color: #D9436B;
    transform: translateY(-2px);
    box-shadow: 0 15px 30px rgba(33, 28, 78, 0.08);
}
.kpi-title {
    font-size: 0.78rem;
    font-weight: 800;
    color: #3B3480 !important;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.4rem;
    white-space: nowrap;
}
.kpi-val {
    font-size: 1.85rem;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    color: #211C4E !important;
    white-space: nowrap;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(135deg, #D9436B, #F2A93C) !important;
    color: white !important;
    font-weight: 700;
    font-family: 'Plus Jakarta Sans', sans-serif;
    border-radius: 12px;
    border: none;
    padding: 0.6rem 1.4rem;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    box-shadow: 0 4px 15px rgba(217, 67, 107, 0.3);
    width: 100%;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, #211C4E, #3B3480) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(33, 28, 78, 0.4);
    color: #FFF9EF !important;
}
/* Remove extra spacing around buttons in card grid */
div.stButton {
    margin-top: 0 !important;
    padding-top: 0 !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #211C4E 0%, #3B3480 100%) !important;
    border-right: 1px solid rgba(255,255,255,0.1);
}
section[data-testid="stSidebar"] * {
    color: #FFF9EF !important;
}
div[data-testid="stSidebarUserContent"] label {
    font-weight: 600;
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* ---- Booking Form Styling ---- */

/* Wrap the booking column in a styled card */
div[data-testid="stForm"] {
    background: linear-gradient(135deg, #211C4E 0%, #3B3480 60%, #D9436B 100%) !important;
    border-radius: 24px !important;
    padding: 2rem 1.8rem !important;
    box-shadow: 0 20px 50px rgba(33, 28, 78, 0.25) !important;
}

/* Input fields - background and border */
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
textarea {
    background: rgba(255, 249, 239, 0.12) !important;
    border: 2px solid rgba(242, 169, 60, 0.5) !important;
    border-radius: 12px !important;
    color: #FFF9EF !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
    caret-color: #F2A93C !important;
}
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder,
textarea::placeholder {
    color: rgba(255, 244, 224, 0.55) !important;
}
div[data-baseweb="input"] input:focus,
div[data-baseweb="textarea"] textarea:focus,
textarea:focus {
    border-color: #F2A93C !important;
    box-shadow: 0 0 0 3px rgba(242, 169, 60, 0.25) !important;
    background: rgba(255, 249, 239, 0.2) !important;
}

/* Labels inside the form */
div[data-testid="stForm"] label,
div[data-testid="stForm"] .stTextInput label,
div[data-testid="stForm"] .stTextArea label,
div[data-testid="stForm"] .stDateInput label,
div[data-testid="stForm"] .stSlider label,
div[data-testid="stForm"] p {
    color: #FFF4E0 !important;
    font-weight: 600 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* Slider track color */
div[data-testid="stForm"] div[data-testid="stSlider"] div[role="slider"] {
    background: #F2A93C !important;
}

/* Date input fields */
div[data-testid="stForm"] div[data-baseweb="input"] {
    background: rgba(255, 249, 239, 0.12) !important;
    border-radius: 12px !important;
}

/* ── Submit button inside form (Sign In / Create Account) ── */
div[data-testid="stForm"] div.stFormSubmitButton > button {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(120deg, #F2A93C 0%, #D9436B 50%, #8B1A5F 100%) !important;
    background-size: 200% 200% !important;
    animation: btnGradientShift 3s ease infinite alternate !important;
    color: #FFFFFF !important;
    font-weight: 900 !important;
    font-size: 1.05rem !important;
    letter-spacing: 0.8px !important;
    text-transform: uppercase !important;
    border-radius: 50px !important;
    padding: 0.9rem 2rem !important;
    width: 100% !important;
    margin-top: 1rem !important;
    border: none !important;
    box-shadow:
        0 0 0 0 rgba(242,169,60,0),
        0 10px 35px rgba(217,67,107,0.45),
        inset 0 1px 0 rgba(255,255,255,0.25) !important;
    transition: all 0.35s cubic-bezier(0.23,1,0.32,1) !important;
    cursor: pointer !important;
}
div[data-testid="stForm"] div.stFormSubmitButton > button::before {
    content: '' !important;
    position: absolute !important;
    top: 0 !important; left: -100% !important;
    width: 60% !important; height: 100% !important;
    background: linear-gradient(120deg, transparent, rgba(255,255,255,0.3), transparent) !important;
    animation: btnShimmer 2.5s ease-in-out infinite !important;
    pointer-events: none !important;
}
div[data-testid="stForm"] div.stFormSubmitButton > button:hover {
    transform: translateY(-4px) scale(1.02) !important;
    box-shadow:
        0 0 25px rgba(217,67,107,0.5),
        0 0 60px rgba(242,169,60,0.25),
        0 18px 50px rgba(217,67,107,0.55),
        inset 0 1px 0 rgba(255,255,255,0.3) !important;
    background: linear-gradient(120deg, #FFB84D 0%, #E8527A 50%, #A0255A 100%) !important;
}
div[data-testid="stForm"] div.stFormSubmitButton > button:active {
    transform: translateY(-1px) scale(0.99) !important;
}
@keyframes btnGradientShift {
    0%   { background-position: 0% 50%; }
    100% { background-position: 100% 50%; }
}
@keyframes btnShimmer {
    0%   { left: -100%; }
    60%  { left: 130%; }
    100% { left: 130%; }
}

/* Style Streamlit tabs inside Auth screen */
button[data-baseweb="tab"] {
    background-color: rgba(33, 28, 78, 0.06) !important;
    border-radius: 12px !important;
    padding: 0.5rem 1.8rem !important;
    margin: 0 4px !important;
    color: #6B6080 !important;
    font-weight: 700 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    border: 1px solid transparent !important;
}

button[data-baseweb="tab"]:hover {
    background-color: rgba(217, 67, 107, 0.1) !important;
    color: #D9436B !important;
    transform: translateY(-1px) !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #211C4E 0%, #D9436B 100%) !important;
    color: #FFF9EF !important;
    box-shadow: 0 8px 24px rgba(217, 67, 107, 0.25) !important;
    border-color: rgba(255,255,255,0.1) !important;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------
# Session state defaults
# ---------------------------------------------------------------
if "selected_homestay" not in st.session_state:
    st.session_state.selected_homestay = None
if "just_registered_owner" not in st.session_state:
    st.session_state.just_registered_owner = None

# Auth session state
if "guest_logged_in" not in st.session_state:
    st.session_state.guest_logged_in = False
if "guest_user" not in st.session_state:
    st.session_state.guest_user = None
if "owner_logged_in" not in st.session_state:
    st.session_state.owner_logged_in = False
if "owner_user" not in st.session_state:
    st.session_state.owner_user = None

# Main portal choice: None = show landing, 'guest' = guest side, 'owner' = owner side
if "portal_choice" not in st.session_state:
    st.session_state.portal_choice = None

# Support direct booking links via query parameters (e.g. ?stay_id=1)
if "stay_id" in st.query_params:
    try:
        st.session_state.selected_homestay = int(st.query_params["stay_id"])
    except ValueError:
        pass


# ---------------------------------------------------------------
# Helper: Render Auth screen — Premium Split Layout
# ---------------------------------------------------------------
# ---------------------------------------------------------------
# Helper: Unified Main Login Screen — Premium Split Layout
# ---------------------------------------------------------------
def render_auth_screen(role: str):
    import textwrap
    icon       = "\U0001F33F" if role == "guest" else "\U0001F511"
    role_name  = "Guest"      if role == "guest" else "Owner"
    accent1    = "#6B52F5"    if role == "guest" else "#D9436B"
    accent2    = "#3B8CFF"    if role == "guest" else "#F2A93C"
    bg_deep    = "#0B0820"    if role == "guest" else "#120610"
    panel_grad = "linear-gradient(145deg,#1a0e40,#211C4E,#0d2454)" if role == "guest" else "linear-gradient(145deg,#2a0718,#7B1F3A,#3a0d0d)"
    card_border= "rgba(107,82,245,0.35)" if role == "guest" else "rgba(217,67,107,0.35)"
    glow_color = "rgba(107,82,245,0.4)"  if role == "guest" else "rgba(217,67,107,0.4)"
    tagline    = "Find your perfect nature escape" if role == "guest" else "List your property & start earning"
    features   = [
        ("\U0001F3D4\uFE0F", "300+ verified nature stays across India"),
        ("\U0001F4B0", "Best prices, no hidden fees"),
        ("\U0001F4AC", "24/7 guest support"),
        ("\u2B50", "Trusted by 10,000+ travellers"),
    ] if role == "guest" else [
        ("\U0001F4C8", "Reach thousands of nature travellers"),
        ("\U0001F3E0", "Free property listing"),
        ("\U0001F4B3", "Fast & secure payouts"),
        ("\U0001F6E1\uFE0F", "Host protection guarantee"),
    ]

    # ── Full-page background + hide sidebar ──
    st.markdown(textwrap.dedent(f"""
    <style>
    .stApp {{
        background: radial-gradient(ellipse at 15% 40%, {accent1}22 0%, {bg_deep} 55%, #010310 100%) !important;
    }}
    section[data-testid="stSidebar"] {{ display: none !important; }}
    [data-testid="stSidebar"] + section {{ margin-left: 0 !important; }}
    header[data-testid="stHeader"] {{ background: transparent !important; }}

    /* Tab styling for auth screen */
    div[data-testid="stTabs"] button[data-baseweb="tab"] {{
        background: rgba(255,255,255,0.04) !important;
        border-radius: 12px !important;
        color: rgba(200,190,255,0.6) !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        padding: 0.6rem 2rem !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        transition: all 0.3s ease !important;
    }}
    div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {{
        background: linear-gradient(135deg, {accent1}55, {accent2}33) !important;
        border-color: {accent1}88 !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 20px {glow_color} !important;
    }}
    div[data-testid="stTabs"] [data-testid="stTab"] {{
        gap: 8px !important;
    }}

    /* Auth input fields */
    .auth-page div[data-baseweb="input"] input {{
        background: rgba(255,255,255,0.07) !important;
        border: 1.5px solid rgba(255,255,255,0.12) !important;
        border-radius: 14px !important;
        color: #EEE8FF !important;
        font-size: 0.95rem !important;
        padding: 0.75rem 1rem !important;
        transition: all 0.3s ease !important;
    }}
    .auth-page div[data-baseweb="input"] input:focus {{
        border-color: {accent1} !important;
        box-shadow: 0 0 0 3px {glow_color} !important;
        background: rgba(255,255,255,0.1) !important;
    }}
    .auth-page div[data-baseweb="input"] input::placeholder {{
        color: rgba(200,185,255,0.35) !important;
    }}
    .auth-page label {{
        color: rgba(210,200,255,0.8) !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        letter-spacing: 0.3px !important;
    }}
    </style>
    <div class="auth-page"></div>
    """), unsafe_allow_html=True)

    # ── Back button to return to the portal landing page ──
    if st.button("\u2190  Back to Main Portal", key="auth_back_btn"):
        st.session_state.portal_choice = None
        st.session_state.guest_logged_in = False
        st.session_state.guest_user = None
        st.session_state.owner_logged_in = False
        st.session_state.owner_user = None
        st.rerun()

    # ── Split layout ──
    left, gap, right = st.columns([5, 0.3, 5])

    # ════ LEFT: Brand panel ════
    with left:
        feats_html = "".join(
            f'<div style="display:flex;align-items:center;gap:0.8rem;margin-bottom:0.9rem;">'
            f'<span style="font-size:1.4rem;">{e}</span>'
            f'<span style="color:rgba(220,210,255,0.75);font-size:0.9rem;font-weight:500;">{t}</span>'
            f'</div>'
            for e, t in features
        )
        st.markdown(f"""
<div style="background:{panel_grad}; border-radius:32px; padding:3.5rem 3rem; min-height:520px; display:flex; flex-direction:column; justify-content:center; border:1.5px solid {card_border}; box-shadow:0 30px 80px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.08); position:relative; overflow:hidden;">
<div style="position:absolute; width:300px; height:300px; border-radius:50%; top:-80px; right:-80px; background:radial-gradient(circle,{accent1}44, transparent 70%); pointer-events:none;"></div>
<div style="position:absolute; width:200px; height:200px; border-radius:50%; bottom:-50px; left:-50px; background:radial-gradient(circle,{accent2}33, transparent 70%); pointer-events:none;"></div>
<div style="margin-bottom:2rem; position:relative; z-index:1;">
<div style="display:inline-flex; align-items:center; justify-content:center; width:70px; height:70px; border-radius:20px; background:linear-gradient(135deg,{accent1},{accent2}); box-shadow:0 8px 30px {glow_color}; font-size:2rem; margin-bottom:1.2rem;">{icon}</div>
<div style="font-family:'Playfair Display',serif; font-size:3rem; font-weight:900; background:linear-gradient(135deg,#FFFFFF,{accent2}CC); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; line-height:1; letter-spacing:-1px; margin-bottom:0.5rem;">VanaVas</div>
<div style="color:rgba(200,185,255,0.65); font-size:0.85rem; font-weight:600; letter-spacing:2px; text-transform:uppercase; margin-bottom:0.6rem;">Nature Homestays India</div>
<div style="display:inline-block; background:linear-gradient(135deg,{accent1}33,{accent2}22); border:1px solid {accent1}55; border-radius:50px; padding:0.35rem 1rem; color:rgba(220,205,255,0.85); font-size:0.8rem; font-weight:700;">{role_name} Portal &#183; {tagline}</div>
</div>
<div style="position:relative; z-index:1;">
<div style="color:rgba(200,185,255,0.45); font-size:0.72rem; font-weight:800; letter-spacing:2px; text-transform:uppercase; margin-bottom:1.2rem;">Why VanaVas?</div>
{feats_html}
</div>
<div style="border-top:1px solid rgba(255,255,255,0.07); margin-top:2rem; padding-top:1.2rem; color:rgba(180,165,255,0.4); font-size:0.75rem; font-weight:600; position:relative; z-index:1;">&#127807;&nbsp; Trusted by nature lovers across India</div>
</div>
        """, unsafe_allow_html=True)

    # ════ RIGHT: Login / Signup form ════
    with right:
        st.markdown(f"""
<div style="
    background: rgba(255,255,255,0.04);
    border-radius: 28px;
    padding: 2.5rem 2rem 1rem 2rem;
    border: 1.5px solid {card_border};
    box-shadow: 0 20px 60px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.07);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    margin-top: 0.5rem;
">
    <div style="
        font-family:'Playfair Display',serif;
        font-size:1.8rem; font-weight:900;
        background:linear-gradient(135deg,#FFFFFF,{accent2}CC);
        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
        background-clip:text; margin-bottom:0.3rem;
    ">Welcome back</div>
    <div style="color:rgba(200,185,255,0.5); font-size:0.85rem; margin-bottom:1.5rem;">
        Sign in or create a new {role_name.lower()} account
    </div>
</div>
        """, unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["\U0001F513  Sign In", "\U0001F680  Create Account"])

        with tab1:
            with st.form(f"{role}_login_form"):
                st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
                email    = st.text_input("\U0001F4E7  Email Address", placeholder="yourname@gmail.com")
                password = st.text_input("\U0001F512  Password",      type="password", placeholder="Enter your password")
                st.markdown("<div style='height:0.3rem'></div>", unsafe_allow_html=True)
                submitted = st.form_submit_button("\u26A1  Sign In  \u2192", use_container_width=True)

                if submitted:
                    if not email or not password:
                        st.error("Please fill in all fields.")
                    else:
                        ok, result = db.login_user(email, password, role)
                        if ok:
                            if role == "guest":
                                st.session_state.guest_logged_in = True
                                st.session_state.guest_user = dict(result)
                            else:
                                st.session_state.owner_logged_in = True
                                st.session_state.owner_user = dict(result)
                            st.rerun()
                        else:
                            st.error(result)

        with tab2:
            with st.form(f"{role}_signup_form"):
                st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
                full_name = st.text_input("\U0001F464  Full Name",    placeholder="Your full name")
                email     = st.text_input("\U0001F4E7  Email Address", placeholder="yourname@gmail.com")
                password  = st.text_input("\U0001F512  Password",      type="password", placeholder="Min 6 characters")
                st.markdown("<div style='height:0.3rem'></div>", unsafe_allow_html=True)
                submitted = st.form_submit_button("\U0001F680  Create Account", use_container_width=True)

                if submitted:
                    if not full_name or not email or not password:
                        st.error("Please fill in all fields.")
                    elif len(password) < 6:
                        st.error("Password must be 6+ characters.")
                    else:
                        ok, result = db.register_user(full_name, email, password, role)
                        if ok:
                            ok2, user = db.login_user(email, password, role)
                            if ok2:
                                if role == "guest":
                                    st.session_state.guest_logged_in = True
                                    st.session_state.guest_user = dict(user)
                                else:
                                    st.session_state.owner_logged_in = True
                                    st.session_state.owner_user = dict(user)
                                st.rerun()
                        else:
                            st.error(result)

        st.markdown(f"""
        <div style="text-align:center; margin-top:1.5rem; color:rgba(160,145,210,0.4); font-size:0.72rem; padding-bottom:0.5rem;">
            &#127807;&nbsp; VanaVas India &nbsp;&#183;&nbsp; Your nature stay awaits
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------------
# MAIN PORTAL LANDING PAGE
# ---------------------------------------------------------------
if st.session_state.portal_choice is None:
    st.markdown("""
    <style>
    /* ── Dark cosmic background ── */
    .stApp {
        background: radial-gradient(ellipse at 20% 50%, #1a0533 0%, #0d0820 40%, #010310 100%) !important;
    }
    section[data-testid="stSidebar"] { display: none !important; }
    [data-testid="stSidebar"] + section { margin-left: 0 !important; }
    header[data-testid="stHeader"] { background: transparent !important; }

    /* ── Floating orbs ── */
    .orb {
        position: fixed; border-radius: 50%;
        filter: blur(80px); opacity: 0.18; pointer-events: none; z-index: 0;
        animation: orbFloat 8s ease-in-out infinite alternate;
    }
    .orb1 { width:500px; height:500px; top:-100px; left:-150px;
             background: radial-gradient(circle, #5B2C8D, #211C4E); }
    .orb2 { width:400px; height:400px; bottom:-80px; right:-100px;
             background: radial-gradient(circle, #D9436B, #7B1F3A); animation-delay: -3s; }
    .orb3 { width:300px; height:300px; top:40%; left:40%;
             background: radial-gradient(circle, #F2A93C, #D94F0B); animation-delay: -5s; opacity: 0.10; }
    @keyframes orbFloat {
        0%   { transform: translate(0,0) scale(1); }
        100% { transform: translate(30px,50px) scale(1.15); }
    }
    @keyframes logoGlow {
        0%   { box-shadow: 0 0 40px rgba(100,80,220,0.35), 0 0 80px rgba(200,50,100,0.15); }
        100% { box-shadow: 0 0 80px rgba(100,80,220,0.6), 0 0 140px rgba(200,50,100,0.35); }
    }

    /* ── Guest card ── */
    div[data-testid="column"]:nth-child(1) div[data-testid="stButton"] > button {
        width: 100% !important;
        min-height: 280px !important;
        border-radius: 32px !important;
        background: linear-gradient(145deg,
            rgba(33,28,78,0.85) 0%, rgba(59,52,128,0.75) 50%, rgba(26,82,118,0.80) 100%) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border: 1.5px solid rgba(130,100,255,0.35) !important;
        color: #EEE8FF !important;
        font-family: 'Playfair Display', serif !important;
        font-size: 2.2rem !important;
        font-weight: 900 !important;
        box-shadow: 0 0 0 1px rgba(100,80,220,0.2), 0 20px 60px rgba(33,28,78,0.55),
                    inset 0 1px 0 rgba(255,255,255,0.12) !important;
        transition: all 0.4s cubic-bezier(0.23,1,0.32,1) !important;
        cursor: pointer !important;
        letter-spacing: -0.5px !important;
    }
    div[data-testid="column"]:nth-child(1) div[data-testid="stButton"] > button:hover {
        transform: translateY(-12px) scale(1.03) !important;
        border-color: rgba(160,130,255,0.7) !important;
        box-shadow: 0 0 40px rgba(100,80,220,0.4), 0 0 80px rgba(100,80,220,0.15),
                    0 30px 80px rgba(33,28,78,0.7), inset 0 1px 0 rgba(255,255,255,0.2) !important;
        background: linear-gradient(145deg,
            rgba(45,37,102,0.95) 0%, rgba(80,70,170,0.85) 50%, rgba(30,106,153,0.90) 100%) !important;
    }

    /* ── Owner card ── */
    div[data-testid="column"]:nth-child(3) div[data-testid="stButton"] > button {
        width: 100% !important;
        min-height: 280px !important;
        border-radius: 32px !important;
        background: linear-gradient(145deg,
            rgba(123,31,58,0.85) 0%, rgba(190,50,90,0.75) 50%, rgba(200,120,30,0.80) 100%) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border: 1.5px solid rgba(255,100,130,0.35) !important;
        color: #FFF2E8 !important;
        font-family: 'Playfair Display', serif !important;
        font-size: 2.2rem !important;
        font-weight: 900 !important;
        box-shadow: 0 0 0 1px rgba(220,80,100,0.2), 0 20px 60px rgba(120,30,60,0.55),
                    inset 0 1px 0 rgba(255,255,255,0.12) !important;
        transition: all 0.4s cubic-bezier(0.23,1,0.32,1) !important;
        cursor: pointer !important;
        letter-spacing: -0.5px !important;
    }
    div[data-testid="column"]:nth-child(3) div[data-testid="stButton"] > button:hover {
        transform: translateY(-12px) scale(1.03) !important;
        border-color: rgba(255,150,150,0.7) !important;
        box-shadow: 0 0 40px rgba(220,70,100,0.45), 0 0 80px rgba(220,70,100,0.15),
                    0 30px 80px rgba(120,30,60,0.7), inset 0 1px 0 rgba(255,255,255,0.2) !important;
        background: linear-gradient(145deg,
            rgba(158,40,73,0.95) 0%, rgba(220,80,120,0.85) 50%, rgba(240,180,70,0.90) 100%) !important;
    }
    div[data-testid="column"] img {
        max-width: 70% !important;
        margin: 0 auto 1.2rem auto !important;
        display: block !important;
        border-radius: 28px !important;
        border: 1.5px solid rgba(255,255,255,0.08) !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.4) !important;
        transition: all 0.4s cubic-bezier(0.23,1,0.32,1) !important;
    }
    div[data-testid="column"]:hover img {
        transform: translateY(-4px) scale(1.02) !important;
        box-shadow: 0 16px 40px rgba(0,0,0,0.5) !important;
    }
    </style>

    <!-- Floating orbs -->
    <div class="orb orb1"></div>
    <div class="orb orb2"></div>
    <div class="orb orb3"></div>
    """, unsafe_allow_html=True)

    # ── Logo only ──
    st.markdown("""
    <div style="text-align:center; padding: 5rem 1rem 3rem 1rem; position:relative; z-index:1;">
        <div style="
            display:inline-flex; align-items:center; justify-content:center;
            width:90px; height:90px; border-radius:50%;
            background:radial-gradient(circle, rgba(80,60,180,0.5), rgba(200,50,100,0.3));
            box-shadow: 0 0 60px rgba(100,80,220,0.4), 0 0 120px rgba(200,50,100,0.2);
            margin:0 auto 1.2rem auto;
            animation: logoGlow 3s ease-in-out infinite alternate;
        "><span style="font-size:2.5rem;">&#127807;</span></div>
        <div style="
            font-family:'Playfair Display',serif; font-size:3.5rem; font-weight:900;
            background:linear-gradient(135deg,#FFFFFF 0%,#C8B8FF 40%,#FF88AA 75%,#FFD580 100%);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;
            background-clip:text; letter-spacing:-2px; line-height:1;
        ">VanaVas</div>
    </div>
    """, unsafe_allow_html=True)

    col1, div_col, col2 = st.columns([5, 1, 5])

    with col1:
        st.image("guest_portal.png", use_container_width=True)
        if st.button("Guest Portal", key="btn_guest_portal", use_container_width=True):
            st.session_state.portal_choice = "guest"
            st.rerun()

    with div_col:
        st.markdown("""
        <div style="display:flex;align-items:center;justify-content:center;height:100%;min-height:280px;">
            <div style="writing-mode:vertical-rl;color:rgba(180,160,255,0.2);font-size:0.72rem;font-weight:800;letter-spacing:4px;text-transform:uppercase;">or</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.image("owner_portal.png", use_container_width=True)
        if st.button("Owner Portal", key="btn_owner_portal", use_container_width=True):
            st.session_state.portal_choice = "owner"
            st.rerun()

    st.stop()


# ---------------------------------------------------------------
# Sidebar navigation (shown only after portal is chosen)
# ---------------------------------------------------------------
if st.session_state.portal_choice == "guest":
    default_page_index = 0
elif st.session_state.portal_choice == "owner":
    default_page_index = 1
else:
    default_page_index = 0

st.sidebar.markdown("""
<div style='text-align:center; padding: 0.5rem 0 1rem 0;'>
    <div style='font-size:2rem;'>&#127807;</div>
    <div style='font-family: Playfair Display, serif; font-size:1.5rem; font-weight:800; color:#FFF9EF; letter-spacing:-0.5px;'>VanaVas</div>
    <div style='font-size:0.75rem; color:rgba(255,249,239,0.65); font-weight:500; margin-top:2px;'>Nature Homestays Across India</div>
</div>
""", unsafe_allow_html=True)

if st.sidebar.button("&#8592; Back to Main Portal", key="back_to_portal", use_container_width=True):
    st.session_state.portal_choice = None
    st.session_state.guest_logged_in = False
    st.session_state.guest_user = None
    st.session_state.owner_logged_in = False
    st.session_state.owner_user = None
    st.rerun()

st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigate",
    ["\U0001F3E0 Home Rental (Guests)", "\U0001F511 Owner Portal", "\U0001F4CA Host Dashboard"],
    index=default_page_index,
    label_visibility="collapsed",
)
st.sidebar.markdown("---")

# Show logged-in user info + logout in sidebar
if st.session_state.guest_logged_in and st.session_state.guest_user:
    u = st.session_state.guest_user
    st.sidebar.markdown(f"""
    <div style='background:rgba(255,255,255,0.1);border-radius:12px;padding:0.7rem 1rem;margin-bottom:0.5rem;'>
        <div style='font-size:0.75rem;color:rgba(255,249,239,0.65);'>Signed in as Guest</div>
        <div style='font-weight:700;color:#FFF9EF;font-size:0.9rem;'>👤 {u['full_name']}</div>
        <div style='font-size:0.72rem;color:rgba(255,249,239,0.55);'>{u['email']}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.sidebar.button("🚪 Sign Out (Guest)", use_container_width=True):
        st.session_state.guest_logged_in = False
        st.session_state.guest_user = None
        st.session_state.selected_homestay = None
        st.rerun()

if st.session_state.owner_logged_in and st.session_state.owner_user:
    u = st.session_state.owner_user
    st.sidebar.markdown(f"""
    <div style='background:rgba(255,255,255,0.1);border-radius:12px;padding:0.7rem 1rem;margin-bottom:0.5rem;'>
        <div style='font-size:0.75rem;color:rgba(255,249,239,0.65);'>Signed in as Owner</div>
        <div style='font-weight:700;color:#FFF9EF;font-size:0.9rem;'>🔑 {u['full_name']}</div>
        <div style='font-size:0.72rem;color:rgba(255,249,239,0.55);'>{u['email']}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.sidebar.button("🚪 Sign Out (Owner)", use_container_width=True):
        st.session_state.owner_logged_in = False
        st.session_state.owner_user = None
        st.rerun()

st.sidebar.markdown("Made with 🌿 using **Python + Streamlit**")

# =================================================================
# PAGE 1: HOME RENTAL (Guest side)
# =================================================================
if page == "\U0001F3E0 Home Rental (Guests)":

    # ---- Login gate ----
    if not st.session_state.guest_logged_in:
        render_auth_screen("guest")
        st.stop()

    st.markdown("""
        <div class="hero-banner">
            <div class="hero-title">🌿 VanaVas — Nature Stays Across India</div>
            <div class="hero-sub">From misty rainforests to Himalayan meadows, from backwater villages to desert dunes — find your perfect nature homestay.</div>
        </div>
    """, unsafe_allow_html=True)

    # ---- Booking form view (if a stay is selected) ----
    if st.session_state.selected_homestay:
        stay = db.get_homestay(st.session_state.selected_homestay)
        if stay:
            st.markdown(f'<div class="section-header">Book: {stay["name"]} — {stay["location"]}</div>', unsafe_allow_html=True)

            bcol1, bcol2 = st.columns([1, 1])
            with bcol1:
                st.image(stay["image_url"], use_container_width=True)
                st.write(stay["description"])
                st.markdown(f"**Price:** ₹{stay['price']} / night")

            with bcol2:
                st.markdown("<div style='font-weight:700;color:#FFF4E0;font-size:0.95rem;margin-bottom:8px;'>📅 Select Booking Dates</div>", unsafe_allow_html=True)
                c1, c2 = st.columns(2)
                with c1:
                    checkin = st.date_input("Check-in Date", value=date.today(), min_value=date.today())
                with c2:
                    checkout = st.date_input("Check-out Date", value=date.today() + timedelta(days=2), min_value=date.today())

                num_nights = (checkout - checkin).days
                if num_nights > 0:
                    total_price = num_nights * stay["price"]
                    st.markdown(f"""
                    <div style="background:rgba(242, 169, 60, 0.12); border:1px solid rgba(242, 169, 60, 0.4); border-radius:12px; padding:0.8rem 1.2rem; margin: 12px 0;">
                        <span style="font-size:0.8rem; color:#FFF4E0; font-family:'Plus Jakarta Sans',sans-serif; text-transform:uppercase; letter-spacing:0.5px;">💵 Dynamic Price Calculation</span><br>
                        <span style="font-size:1.15rem; font-weight:700; color:#F2A93C;">₹{stay['price']}</span> x {num_nights} nights = <span style="font-size:1.35rem; font-weight:800; color:#FFF9EF;">₹{total_price}</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error("Check-out date must be after check-in date.")

                with st.form("booking_details_form", clear_on_submit=True):
                    st.markdown("<div style='font-weight:700;color:#FFF4E0;font-size:0.95rem;margin-bottom:8px;'>👤 Guest Contact & Review</div>", unsafe_allow_html=True)
                    guest_name = st.text_input("Full Name *")
                    mobile = st.text_input("Mobile Number *", max_chars=10, placeholder="10-digit number")
                    rating = st.slider("Rate your expected/previous experience (stars)", 1, 5, 5)
                    review = st.text_area("Write a short review / special request", placeholder="Optional, but helps other guests!")

                    submitted = st.form_submit_button("Confirm Booking ✅")

                    if submitted:
                        if not guest_name.strip() or not mobile.strip():
                            st.error("Please fill in your Name and Mobile Number.")
                        elif not mobile.isdigit() or len(mobile) != 10:
                            st.error("Please enter a valid 10-digit mobile number.")
                        elif checkout <= checkin:
                            st.error("Check-out date must be after check-in date.")
                        else:
                            db.add_booking(
                                stay["id"], guest_name.strip(), mobile.strip(),
                                str(checkin), str(checkout), rating, review.strip()
                            )
                            st.success(f"🎉 Booking confirmed for {guest_name}! The host will contact you on {mobile}.")
                            st.balloons()

            # ---- Existing reviews ----
            reviews = db.get_bookings_for_homestay(stay["id"])
            if reviews:
                st.markdown('<div class="section-header">Guest Reviews</div>', unsafe_allow_html=True)
                for r in reviews:
                    stars = "⭐" * (r["rating"] or 0)
                    st.markdown(f"""
                        <div class="owner-card">
                            <b>{r['guest_name']}</b> &nbsp; <span class="stars">{stars}</span><br>
                            <span style="color:#666;">Stayed: {r['checkin']} → {r['checkout']}</span><br>
                            {r['review'] if r['review'] else '<i>No written review.</i>'}
                        </div>
                    """, unsafe_allow_html=True)

            if st.button("⬅ Back to all homestays"):
                st.session_state.selected_homestay = None
                st.query_params.clear()
                st.rerun()

    # ---- Grid / Browse view (if no stay is selected) ----
    else:
        # ---- Search / filter ----
        col1, col2 = st.columns([2, 1])
        with col1:
            search_text = st.text_input("🔍 Search by name or location", placeholder="e.g. Goa, Manali, Udaipur...")
        with col2:
            states = ["All States"] + db.get_all_states()
            selected_state = st.selectbox("📍 Filter by State", states)

        # Category Filter pills
        categories = ["All Stays", "🏔️ Mountains", "🌲 Forest & Jungle", "🌊 Beach & Waterfront", "🏡 Heritage & Farm"]
        if "selected_category" not in st.session_state:
            st.session_state.selected_category = "All Stays"

        st.markdown("<div style='font-size:0.85rem;font-weight:700;color:#FFF4E0;margin-top:8px;'>🏷️ Filter by Category</div>", unsafe_allow_html=True)
        cat_cols = st.columns(len(categories))
        for col, cat in zip(cat_cols, categories):
            with col:
                is_active = (st.session_state.selected_category == cat)
                btn_label = f"✨ {cat}" if is_active else cat
                if st.button(btn_label, key=f"cat_btn_{cat}", use_container_width=True):
                    st.session_state.selected_category = cat
                    st.rerun()

        homestays = db.get_all_homestays(search_state=selected_state, search_text=search_text)

        # Filter by category dynamically
        if st.session_state.selected_category != "All Stays":
            homestays = [s for s in homestays if get_category_by_stay(s["name"], s["description"]) == st.session_state.selected_category]

        st.markdown(f'<div class="section-header">Available Homestays ({len(homestays)})</div>', unsafe_allow_html=True)

        if not homestays:
            st.info("No homestays match your search. Try a different keyword or state.")
        else:
            cols_per_row = 3
            rows = [homestays[i:i + cols_per_row] for i in range(0, len(homestays), cols_per_row)]

            for row in rows:
                cols = st.columns(cols_per_row)
                for col, stay in zip(cols, row):
                    with col:
                        avg_rating, review_count = db.get_average_rating(stay["id"])
                        rating_text = f"⭐ {avg_rating}  ({review_count}" + " reviews)" if avg_rating else "⭐ New listing"

                        # Amenity badges — max 3
                        badges_html = ""
                        if stay["amenities"]:
                            badges_html = "".join(
                                [f'<span class="badge">{a.strip()}</span>'
                                 for a in stay["amenities"].split(",")[:3]]
                            )

                        # Truncate name to 2 lines max via CSS, description to 2 lines
                        desc_short = stay["description"][:90] + "…" if len(stay["description"]) > 90 else stay["description"]

                        card_html = f"""
                        <div class="stay-card">
                            <img class="stay-card-img" src="{stay['image_url']}" alt="{stay['name']}">
                            <div class="stay-card-body">
                                <div class="stay-name" style="overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;">{stay['name']}</div>
                                <div class="stay-location">📍 {stay['location']}</div>
                                <div style="font-size:0.8rem;color:#888;margin:4px 0 6px 0;font-family:'Plus Jakarta Sans',sans-serif;">{desc_short}</div>
                                <div>{badges_html}</div>
                            </div>
                            <div class="stay-card-footer">
                                <span class="stay-price-badge">₹{stay['price']}/night</span>
                                <span class="stay-rating-small">{rating_text}</span>
                            </div>
                        </div>
                        """
                        st.markdown(card_html, unsafe_allow_html=True)

                        if st.button("🛏 Book This Stay", key=f"book_btn_{stay['id']}"):
                            st.session_state.selected_homestay = stay["id"]
                            st.rerun()

# =================================================================
# PAGE 2: OWNER PORTAL
# =================================================================
elif page == "\U0001F511 Owner Portal":

    # ---- Login gate ----
    if not st.session_state.owner_logged_in:
        render_auth_screen("owner")
        st.stop()

    st.markdown("""
        <div class="hero-banner">
            <div class="hero-title">🌿 List on VanaVas</div>
            <div class="hero-sub">Register your nature property and connect with thousands of travellers seeking authentic, eco-friendly stays across India.</div>
        </div>
    """, unsafe_allow_html=True)

    indian_states = [
        "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", "Goa",
        "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
        "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland",
        "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
        "Uttar Pradesh", "Uttarakhand", "West Bengal", "Andaman and Nicobar Islands",
        "Puducherry", "Ladakh", "Jammu and Kashmir", "Delhi", "Chandigarh"
    ]

    tab_register, tab_manage = st.tabs(["🚀 Register New Stay", "✏️ Edit / Manage Stays"])

    with tab_register:
        st.markdown('<div class="section-header">Owner Registration Form</div>', unsafe_allow_html=True)

        with st.form("owner_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                owner_name = st.text_input("Owner Full Name *")
                mobile = st.text_input("Mobile Number *", max_chars=10, placeholder="10-digit number")
                state = st.selectbox("State *", indian_states)
                city_area = st.text_input("City / Area *", placeholder="e.g. Munnar")
            with col2:
                home_name = st.text_input("Homestay Name *", placeholder="e.g. Green Valley Cottage")
                price = st.number_input("Price per night (₹) *", min_value=100, step=100, value=1500)
                amenities = st.text_input("Amenities (comma separated)", placeholder="Wi-Fi, AC, Breakfast Included")

            details = st.text_area("Basic Details / Description *", placeholder="Tell guests about your homestay, rooms, surroundings, house rules, etc.")

            photos = st.file_uploader(
                "Upload Home Photos (you can select multiple)",
                type=["png", "jpg", "jpeg"],
                accept_multiple_files=True,
            )

            submitted = st.form_submit_button("Register Homestay 🚀")

            if submitted:
                if not owner_name.strip() or not mobile.strip() or not city_area.strip() or not home_name.strip() or not details.strip():
                    st.error("Please fill in all required (*) fields.")
                elif not mobile.isdigit() or len(mobile) != 10:
                    st.error("Please enter a valid 10-digit mobile number.")
                else:
                    # Save owner
                    owner_id = db.add_owner(owner_name.strip(), f"{city_area.strip()}, {state}", mobile.strip(), details.strip())

                    # Save uploaded photos to disk
                    saved_paths = []
                    for photo in photos or []:
                        file_path = os.path.join(UPLOAD_DIR, f"{owner_id}_{photo.name}")
                        with open(file_path, "wb") as f:
                            f.write(photo.getbuffer())
                        saved_paths.append(file_path)

                    display_image = saved_paths[0] if saved_paths else "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800"

                    db.add_homestay(
                        name=home_name.strip(),
                        state=state,
                        location=f"{city_area.strip()}, {state}",
                        price=int(price),
                        description=details.strip(),
                        image_url=display_image,
                        local_images=",".join(saved_paths) if saved_paths else None,
                        owner_id=owner_id,
                        amenities=amenities.strip() if amenities.strip() else "Wi-Fi, Basic Amenities",
                    )

                    st.session_state.just_registered_owner = owner_id
                    st.success(f"🎉 Thank you {owner_name}! Your homestay '{home_name}' has been listed successfully.")
                    st.balloons()

    with tab_manage:
        st.markdown('<div class="section-header">Edit Your Registered Stays</div>', unsafe_allow_html=True)
        lookup_mobile = st.text_input("📞 Enter registered mobile number to find your stays", placeholder="10-digit number", key="lookup_mobile")
        
        if lookup_mobile:
            if not lookup_mobile.isdigit() or len(lookup_mobile) != 10:
                st.error("Please enter a valid 10-digit mobile number.")
            else:
                owner_stays = db.get_homestays_by_owner_mobile(lookup_mobile)
                if not owner_stays:
                    st.info("No homestays found for this mobile number.")
                else:
                    stay_options = {s["name"]: s for s in owner_stays}
                    selected_stay_name = st.selectbox("Select homestay to edit", list(stay_options.keys()))
                    
                    if selected_stay_name:
                        edit_stay = stay_options[selected_stay_name]
                        
                        # Form to edit details
                        with st.form("edit_homestay_form"):
                            st.markdown(f"### Edit: {edit_stay['name']}")
                            e_name = st.text_input("Homestay Name *", value=edit_stay["name"])
                            e_state = st.selectbox("State *", indian_states, index=indian_states.index(edit_stay["state"]) if edit_stay["state"] in indian_states else 0)
                            e_location = st.text_input("Location / City *", value=edit_stay["location"])
                            e_price = st.number_input("Price per night (₹) *", min_value=100, step=100, value=int(edit_stay["price"]))
                            e_amenities = st.text_input("Amenities", value=edit_stay["amenities"] or "")
                            e_description = st.text_area("Basic Details / Description *", value=edit_stay["description"] or "")
                            
                            update_submitted = st.form_submit_button("Update Homestay Details 💾")
                            if update_submitted:
                                if not e_name.strip() or not e_location.strip() or not e_description.strip():
                                    st.error("Please fill in all required (*) fields.")
                                else:
                                    db.update_homestay(
                                        edit_stay["id"],
                                        e_name.strip(),
                                        e_state,
                                        e_location.strip(),
                                        int(e_price),
                                        e_description.strip(),
                                        e_amenities.strip()
                                    )
                                    st.success(f"🎉 Homestay '{e_name}' updated successfully!")
                                    st.rerun()

    # ---- Show this owner's listings ----
    if st.session_state.just_registered_owner:
        st.markdown('<div class="section-header">Your Registered Homestay(s)</div>', unsafe_allow_html=True)
        my_stays = db.get_owner_homestays(st.session_state.just_registered_owner)
        for stay in my_stays:
            c1, c2 = st.columns([1, 3])
            with c1:
                st.image(stay["image_url"], use_container_width=True)
            with c2:
                st.markdown(f"""
                    <div class="owner-card">
                        <b>{stay['name']}</b><br>
                        📍 {stay['location']} &nbsp; | &nbsp; ₹{stay['price']} / night<br>
                        {stay['description']}
                    </div>
                """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-header">All Owner-Listed Homestays</div>', unsafe_allow_html=True)
    all_owner_listings = db.get_all_owner_listings()
    if not all_owner_listings:
        st.info("No owner-submitted homestays yet. Be the first to register above!")
    else:
        for stay in all_owner_listings:
            c1, c2 = st.columns([1, 3])
            with c1:
                st.image(stay["image_url"], use_container_width=True)
            with c2:
                st.markdown(f"""
                    <div class="owner-card">
                        <b>{stay['name']}</b> — listed by {stay['owner_name']}<br>
                        📍 {stay['location']} &nbsp; | &nbsp; ₹{stay['price']} / night &nbsp; | &nbsp; 📞 {stay['owner_mobile']}<br>
                        {stay['description']}
                    </div>
                """, unsafe_allow_html=True)

# =================================================================
# PAGE 3: HOST DASHBOARD
# =================================================================
else:
    st.markdown("""
        <div class="hero-banner">
            <div class="hero-title">🌿 VanaVas Host Dashboard</div>
            <div class="hero-sub">Track guest bookings, view total earnings, and manage your nature properties — all in one place.</div>
        </div>
    """, unsafe_allow_html=True)

    bookings = db.get_all_bookings()
    total_bookings = len(bookings)
    total_revenue = 0
    ratings = []
    
    for b in bookings:
        try:
            from datetime import datetime
            delta = datetime.strptime(b["checkout"], "%Y-%m-%d") - datetime.strptime(b["checkin"], "%Y-%m-%d")
            nights = max(1, delta.days)
        except Exception:
            nights = 1
        total_revenue += nights * (b["homestay_price"] or 0)
        if b["rating"]:
            ratings.append(b["rating"])
            
    avg_rating = round(sum(ratings) / len(ratings), 1) if ratings else "N/A"

    # KPIs
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title">Total Bookings</div>
                <div class="kpi-val">{total_bookings}</div>
            </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title">Total Revenue</div>
                <div class="kpi-val">₹{total_revenue:,}</div>
            </div>
        """, unsafe_allow_html=True)
    with c3:
        rating_val = f"⭐ {avg_rating}" if avg_rating != "N/A" else "N/A"
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title">Avg Guest Rating</div>
                <div class="kpi-val">{rating_val}</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">All Guest Bookings</div>', unsafe_allow_html=True)
    if not bookings:
        st.info("No bookings have been made yet. When guests book from the Home Rental page, their bookings will appear here.")
    else:
        for b in bookings:
            stars = "⭐" * (b["rating"] or 0)
            st.markdown(f"""
                <div class="owner-card" style="border-left: 6px solid #F2A93C;">
                    <b style="font-size:1.15rem; color:#24316B;">{b['guest_name']}</b> &nbsp; | &nbsp; 📞 {b['mobile']}<br>
                    🏨 <b>Stay:</b> {b['homestay_name']}<br>
                    📅 <b>Dates:</b> {b['checkin']} → {b['checkout']}<br>
                    ⭐ <b>Expected/Previous Experience:</b> <span class="stars">{stars}</span><br>
                    💬 <b>Review / Special Request:</b> {b['review'] if b['review'] else '<i>No comments/special requests.</i>'}
                </div>
            """, unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════════
# 🤖 GLOBAL FLOATING FAQ CHAT WIDGET
# ═════════════════════════════════════════════════════════════════
st.markdown("""<div id="vana-chat-widget" style="position: fixed; bottom: 25px; right: 25px; z-index: 999999; font-family: 'Plus Jakarta Sans', sans-serif;"><div id="chat-btn" onclick="toggleChat()" style="background: linear-gradient(135deg, rgb(33,28,78) 0%, rgb(217,67,107) 100%); width: 55px; height: 55px; border-radius: 50%; box-shadow: 0 8px 24px rgba(217, 67, 107, 0.4); display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.3s ease;"><span style="font-size: 1.6rem; color: white;">\U0001F4AC</span></div><div id="chat-box" style="display: none; position: absolute; bottom: 70px; right: 0; width: 320px; height: 400px; background: white; border-radius: 16px; box-shadow: 0 12px 40px rgba(0,0,0,0.15); border: 2px solid rgb(240,230,210); overflow: hidden; flex-direction: column;"><div style="background: linear-gradient(135deg, rgb(33,28,78) 0%, rgb(59,52,128) 100%); padding: 0.8rem 1rem; color: white; display: flex; align-items: center; justify-content: space-between;"><div><div style="font-weight: 800; font-size: 0.95rem;">\U0001F33F VanaVas Assistant</div><div style="font-size: 0.72rem; opacity: 0.8;">Ask me anything about your stay</div></div><span onclick="toggleChat()" style="cursor: pointer; font-size: 1.5rem; font-weight: bold; line-height: 1;">×</span></div><div id="chat-messages" style="flex: 1; padding: 1rem; overflow-y: auto; font-size: 0.82rem; background: rgb(250,247,242); display: flex; flex-direction: column; gap: 0.8rem;"><div style="background: rgb(234,227,210); padding: 0.6rem 0.8rem; border-radius: 12px 12px 12px 0px; max-width: 85%; align-self: flex-start; color: rgb(33,28,78);">Hello! How can I help you today? Please click one of the questions below or type a message.</div></div><div style="padding: 0.5rem; background: white; border-top: 1px solid rgb(238,238,238); display: flex; flex-wrap: wrap; gap: 4px; max-height: 80px; overflow-y: auto;"><button onclick="askQuestion('How do I book?')" style="background: rgb(250,247,242); border: 1px solid rgb(217,67,107); border-radius: 8px; font-size: 0.7rem; padding: 3px 6px; cursor: pointer; color: rgb(217,67,107); font-weight: 600; outline: none;">How to book? \U0001F5FA\uFE0F</button><button onclick="askQuestion('Is breakfast included?')" style="background: rgb(250,247,242); border: 1px solid rgb(217,67,107); border-radius: 8px; font-size: 0.7rem; padding: 3px 6px; cursor: pointer; color: rgb(217,67,107); font-weight: 600; outline: none;">Breakfast \U0001F373</button><button onclick="askQuestion('Cancellation policy')" style="background: rgb(250,247,242); border: 1px solid rgb(217,67,107); border-radius: 8px; font-size: 0.7rem; padding: 3px 6px; cursor: pointer; color: rgb(217,67,107); font-weight: 600; outline: none;">Cancellation \u21A9\uFE0F</button><button onclick="askQuestion('Can I list my home?')" style="background: rgb(250,247,242); border: 1px solid rgb(217,67,107); border-radius: 8px; font-size: 0.7rem; padding: 3px 6px; cursor: pointer; color: rgb(217,67,107); font-weight: 600; outline: none;">List property \U0001F3E1</button></div><div style="display: flex; border-top: 1px solid rgb(238,238,238); background: white;"><input id="chat-input" type="text" placeholder="Type a message..." style="flex: 1; border: none; padding: 0.8rem; font-size: 0.85rem; outline: none; background: white; color: rgb(51,51,51);" onkeypress="checkEnter(event)" /><button onclick="sendMessage()" style="background: rgb(33,28,78); border: none; color: white; padding: 0 1rem; cursor: pointer; font-size: 0.85rem; font-weight: bold;">Send</button></div></div></div><script>
function toggleChat() {
    var box = document.getElementById('chat-box');
    var btn = document.getElementById('chat-btn');
    if (box.style.display === 'none' || box.style.display === '') {
        box.style.display = 'flex';
        btn.style.transform = 'scale(0.9) rotate(15deg)';
    } else {
        box.style.display = 'none';
        btn.style.transform = 'scale(1) rotate(0deg)';
    }
}
function checkEnter(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
}
function askQuestion(q) {
    appendMsg(q, 'user');
    let answer = "";
    if (q.includes('book')) {
        answer = "To book, browse homestays on the main page, click **'Book This Stay'**, select your dates, fill in your details, and submit! The host will contact you shortly.";
    } else if (q.includes('breakfast')) {
        answer = "Yes! Most VanaVas stays offer complimentary, home-cooked local breakfast. You can coordinate other meals directly with your host.";
    } else if (q.includes('Cancellation')) {
        answer = "We support free cancellations up to 48 hours prior to check-in. For late cancellations, please coordinate directly with the host.";
    } else if (q.includes('list')) {
        answer = "Yes! Navigate to the **'Owner Portal'** in the sidebar, fill in your details and upload photos. Your property will go live on VanaVas instantly.";
    }
    setTimeout(() => appendMsg(answer, 'bot'), 400);
}
function sendMessage() {
    var input = document.getElementById('chat-input');
    var text = input.value.trim();
    if (!text) return;
    appendMsg(text, 'user');
    input.value = '';
    let lower = text.toLowerCase();
    let reply = "I'm not sure about that. Try selecting one of the quick options or ask about 'booking', 'breakfast', 'cancellation', or 'wifi'!";
    if (lower.includes('book') || lower.includes('reserve')) {
        reply = "To book, select any stay on the guest dashboard, click **'Book This Stay'**, pick dates, fill out the form and submit!";
    } else if (lower.includes('breakfast') || lower.includes('food') || lower.includes('meal')) {
        reply = "Fresh, locally-cooked breakfast is included at almost all stays. Lunch/dinner can be arranged directly with your host.";
    } else if (lower.includes('cancel')) {
        reply = "Free cancellations are accepted up to 48 hours before check-in. Contact your host directly for special requests.";
    } else if (lower.includes('list') || lower.includes('host') || lower.includes('owner')) {
        reply = "Go to **Owner Portal** in the sidebar, fill in your stay's details, upload pictures, and click register!";
    } else if (lower.includes('wifi') || lower.includes('internet') || lower.includes('network')) {
        reply = "Most stays feature high-speed Wi-Fi, perfect for workations! You can confirm Wi-Fi availability under the stay's listed amenities.";
    } else if (lower.includes('price') || lower.includes('cost') || lower.includes('cheap')) {
        reply = "We offer stays for all budgets starting from ₹450/night! Use the filters on the main page to find budget-friendly options.";
    }
    setTimeout(() => appendMsg(reply, 'bot'), 400);
}
function appendMsg(text, sender) {
    var container = document.getElementById('chat-messages');
    var div = document.createElement('div');
    if (sender === 'user') {
        div.style.background = 'rgb(33,28,78)';
        div.style.color = 'rgb(255,249,239)';
        div.style.padding = '0.6rem 0.8rem';
        div.style.borderRadius = '12px 12px 0px 12px';
        div.style.alignSelf = 'flex-end';
        div.style.maxWidth = '85%';
    } else {
        div.style.background = 'rgb(234,227,210)';
        div.style.color = 'rgb(33,28,78)';
        div.style.padding = '0.6rem 0.8rem';
        div.style.borderRadius = '12px 12px 12px 0px';
        div.style.alignSelf = 'flex-start';
        div.style.maxWidth = '85%';
    }
    div.style.margin = '4px 0';
    div.innerHTML = text.replace(/\\*\\*(.*?)\\*\\/g, '<b>$1</b>').replace(/\\*(.*?)\\*/g, '<i>$1</i>');
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}
</script>
""", unsafe_allow_html=True)


