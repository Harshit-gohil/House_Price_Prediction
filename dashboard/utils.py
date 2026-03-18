import streamlit as st

def apply_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@400;500;600&display=swap');

    :root {
        --primary-green: #31572C;
        --dark-bg: #0F1A13;
        --page-bg: #EAE4D3;
        --card-white: #FFFFFF;
        --text-dark: #1A1A1A;
        --text-mid: #444444;
        --text-light: #666666;
        --accent-tan: #B08E66;
    }

    .main { background-color: var(--page-bg); font-family: 'Inter', sans-serif; color: var(--text-dark); }
    .stDeployButton { display: none !important; }
    #MainMenu { visibility: hidden !important; }
    header { visibility: hidden !important; }
    footer { visibility: hidden !important; }

    h1, h2, h3, h4 { font-family: 'Playfair Display', serif; color: var(--text-dark) !important; }
    p, span, div, li { color: var(--text-dark); }

    [data-testid="stSidebar"] { 
        background-color: #0A110D !important;
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    [data-testid="stSidebar"] * { 
        color: rgba(234, 228, 211, 0.8) !important; 
    }

    /* Sidebar Radio Button Styling */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
        gap: 0.5rem;
    }

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label {
        background-color: transparent !important;
        padding: 6px 14px !important;
        border-radius: 6px !important;
        transition: 0.2s;
    }

    /* Active Item Highlight */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[data-checked="true"] {
        background-color: rgba(255, 255, 255, 0.1) !important;
    }

    /* Text Style */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] p {
        font-family: 'Playfair Display', serif !important;
        font-size: 1.15rem !important;
        color: #EAE4D3 !important;
    }

    /* Hide Radio Circles */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] [data-testid="stWidgetSelectionColumn"] {
        display: none !important;
    }

    /* Header styling in sidebar */
    [data-testid="stSidebar"] h2 {
        font-family: 'Playfair Display', serif !important;
        text-transform: lowercase;
        font-size: 1.5rem !important;
        margin-bottom: 0px !important;
        padding-bottom: 0px !important;
    }

    .metric-card {
        background-color: #FFFFFF;
        padding: 1.2rem 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--accent-tan);
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        transition: transform 0.2s;
    }
    .metric-card:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(0,0,0,0.1); }
    .metric-title { font-size: 0.78rem; text-transform: uppercase; letter-spacing: 1.2px; color: var(--text-light) !important; margin-bottom: 0.3rem; }
    .metric-value { font-size: 1.65rem; font-weight: 700; color: var(--primary-green) !important; font-family: 'Playfair Display', serif; }

    .insight-card {
        background-color: #FFFFFF;
        padding: 1.5rem 1.8rem;
        border-radius: 12px;
        border-top: 4px solid var(--accent-tan);
        box-shadow: 0 4px 16px rgba(0,0,0,0.07);
        margin-top: 0.5rem;
        color: var(--text-dark) !important;
    }
    .insight-card h3 { font-size: 1.1rem; color: var(--primary-green) !important; margin-bottom: 0.7rem; border-bottom: 1px solid #eee; padding-bottom: 0.5rem; }
    .insight-card p { font-size: 0.93rem; line-height: 1.7; color: var(--text-mid) !important; }
    .insight-card ul { padding-left: 1.4rem; margin-top: 0.5rem; }
    .insight-card ul li { font-size: 0.9rem; color: var(--text-dark) !important; margin-bottom: 0.4rem; line-height: 1.5; }
    .insight-card .tag {
        display: inline-block; background-color: #F4EFE3;
        color: var(--primary-green) !important; font-size: 0.78rem;
        padding: 0.22rem 0.55rem; border-radius: 20px; font-weight: 600;
        margin-right: 0.35rem; margin-top: 0.5rem;
    }

    .estimation-card {
        background: linear-gradient(135deg, #1A231E 0%, #0F1A13 100%);
        color: #FFFFFF !important; padding: 2.5rem; border-radius: 15px;
        text-align: center; box-shadow: 0 15px 35px rgba(0,0,0,0.25); margin-top: 1rem;
    }
    .estimation-card * { color: #FFFFFF !important; }
    .estimation-value { font-family: 'Playfair Display', serif; font-size: 3rem; margin-top: 0.5rem; }

    .stButton > button {
        background-color: var(--primary-green); color: #FFFFFF !important;
        border: none; border-radius: 10px; font-weight: 600; padding: 0.6rem 1.5rem;
        width: 100%; transition: background 0.2s;
    }
    .stButton > button:hover { background-color: #1A231E; color: #FFFFFF !important; }

    .stSelectbox label p, .stNumberInput label p, .stRadio > label p { color: #1A1A1A !important; font-weight: 600 !important; }
    .stSelectbox div[data-baseweb="select"] > div, .stNumberInput input, .stTextInput input {
        background-color: #FFFFFF !important; color: #1A1A1A !important;
        border: 1px solid #D4CCB8 !important; border-radius: 8px;
    }
    div[data-baseweb="popover"] { background-color: #FFFFFF !important; }
    div[data-baseweb="popover"] ul li { color: #1A1A1A !important; background-color: #FFFFFF !important; }
    div[data-baseweb="popover"] ul li:hover { background-color: var(--primary-green) !important; color: #FFFFFF !important; }
    div.stRadio div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p { color: #1A1A1A !important; }
    [data-testid="stSidebar"] div.stRadio div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p { color: #EAE4D3 !important; font-size: 1.05rem; }
    div[data-baseweb="select"] span { color: #1A1A1A !important; }
    .section-divider { border: none; border-top: 1px solid #D4CCB8; margin: 1.5rem 0; }

    @keyframes slideUp { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
    .animate-slide { animation: slideUp 0.5s ease-out forwards; }

    .stat-box {
        background: #FFFFFF; border-radius: 10px; padding: 1rem 1.2rem;
        border-left: 3px solid var(--primary-green); margin-bottom: 0.8rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    .stat-box .stat-label { font-size: 0.8rem; color: var(--text-light) !important; text-transform: uppercase; letter-spacing: 1px; }
    .stat-box .stat-value { font-size: 1.25rem; font-weight: 700; color: var(--primary-green) !important; }

    .model-card {
        background: #FFFFFF; border-radius: 12px; padding: 1.5rem;
        border-top: 4px solid var(--primary-green); box-shadow: 0 4px 16px rgba(0,0,0,0.07);
        margin-bottom: 1.2rem;
    }
    .model-card h4 { color: var(--primary-green) !important; margin-bottom: 0.8rem; }
    .model-card .r2-badge {
        display: inline-block; font-size: 1.5rem; font-weight: 700;
        color: var(--primary-green) !important; font-family: 'Playfair Display', serif;
    }
    </style>
    """, unsafe_allow_html=True)

def format_currency(amount):
    if amount >= 10000000:
        return f"₹ {amount/10000000:.2f} Cr"
    elif amount >= 100000:
        return f"₹ {amount/100000:.2f} L"
    return f"₹ {amount:,.0f}"

def styled_metric(label, value, icon=""):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">{icon} {label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)

def stat_box(label, value):
    st.markdown(f"""
        <div class="stat-box">
            <div class="stat-label">{label}</div>
            <div class="stat-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)

def chart_with_desc(fig, title, description, bullets=None):
    col1, col2 = st.columns([2.5, 1], gap="large")
    with col1:
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        bullets_html = ""
        if bullets:
            items = "".join(f"<li style='margin-bottom:0.5rem;'>{b}</li>" for b in bullets)
            bullets_html = f"<ul style='padding-left:1.2rem; font-size:0.9rem;'>{items}</ul>"
        st.markdown(f"""
            <div class="insight-card animate-slide" style="height: 100%; display: flex; flex-direction: column; justify-content: center; border-radius: 12px; background: #FFFFFF; padding: 1.5rem; margin-top: 2rem;">
                <h3 style="font-size: 1.25rem; font-family: 'Playfair Display', serif; color: #1A231E !important; border-bottom: none; margin-bottom: 0.5rem;"><span style="color:#B08E66;">💡</span> {title}</h3>
                <p style="font-size: 0.95rem; color: #444444 !important; line-height: 1.6; margin-bottom: 1rem;">{description}</p>
                {bullets_html}
            </div>
        """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
