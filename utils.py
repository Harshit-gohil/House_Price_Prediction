import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@400;500;600&display=swap');

        /* Color Variables */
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

        /* Page Background */
        .main {
            background-color: var(--page-bg);
            font-family: 'Inter', sans-serif;
            color: var(--text-dark);
        }

        /* Hide Streamlit default UI elements (Deploy button, hamburger menu) */
        .stDeployButton { display: none !important; }
        #MainMenu { visibility: hidden !important; }
        header { visibility: hidden !important; }
        footer { visibility: hidden !important; }

        /* All headings */
        h1, h2, h3, h4 {
            font-family: 'Playfair Display', serif;
            color: var(--text-dark) !important;
        }

        /* Paragraphs and normal text */
        p, span, div, li {
            color: var(--text-dark);
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: var(--dark-bg);
        }
        [data-testid="stSidebar"] * {
            color: #EAE4D3 !important;
        }
        [data-testid="stSidebarNavLink"][aria-selected="true"] {
            background-color: #2F3E34 !important;
        }

        /* Top Metric Cards */
        .metric-card {
            background-color: #FFFFFF;
            padding: 1.2rem 1.5rem;
            border-radius: 12px;
            border-left: 4px solid var(--accent-tan);
            margin-bottom: 1.2rem;
            box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        }
        .metric-title {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-light) !important;
            margin-bottom: 0.3rem;
        }
        .metric-value {
            font-size: 1.65rem;
            font-weight: 700;
            color: var(--primary-green) !important;
            font-family: 'Playfair Display', serif;
        }

        /* Insight Description Card — placed BELOW chart, not over it */
        .insight-card {
            background-color: #FFFFFF;
            padding: 1.5rem 1.8rem;
            border-radius: 12px;
            border-top: 4px solid var(--accent-tan);
            box-shadow: 0 4px 16px rgba(0,0,0,0.07);
            margin-top: 0.5rem;
            color: var(--text-dark) !important;
        }
        .insight-card h3 {
            font-size: 1.15rem;
            color: var(--primary-green) !important;
            margin-bottom: 0.7rem;
            border-bottom: 1px solid #eee;
            padding-bottom: 0.5rem;
        }
        .insight-card p {
            font-size: 0.95rem;
            line-height: 1.7;
            color: var(--text-mid) !important;
            margin-bottom: 0.8rem;
        }
        .insight-card ul {
            padding-left: 1.4rem;
            margin-top: 0.5rem;
        }
        .insight-card ul li {
            font-size: 0.92rem;
            color: var(--text-dark) !important;
            margin-bottom: 0.4rem;
            line-height: 1.5;
        }
        .insight-card .tag {
            display: inline-block;
            background-color: #F4EFE3;
            color: var(--primary-green) !important;
            font-size: 0.8rem;
            padding: 0.25rem 0.6rem;
            border-radius: 20px;
            font-weight: 600;
            margin-right: 0.4rem;
            margin-top: 0.5rem;
        }

        /* Estimation Result Card */
        .estimation-card {
            background: linear-gradient(135deg, #1A231E 0%, #0F1A13 100%);
            color: #FFFFFF !important;
            padding: 2.5rem;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            margin-top: 1rem;
        }
        .estimation-card * {
            color: #FFFFFF !important;
        }
        .estimation-value {
            font-family: 'Playfair Display', serif;
            font-size: 3.2rem;
            margin-top: 0.5rem;
            color: #FFFFFF !important;
        }

        /* Button */
        .stButton > button {
            background-color: var(--primary-green);
            color: #FFFFFF !important;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            padding: 0.6rem 1.5rem;
            width: 100%;
            transition: background 0.2s;
        }
        .stButton > button:hover {
            background-color: #1A231E;
            color: #FFFFFF !important;
        }

        /* Input Widget Fixes (Selectboxes, text inputs, radio bg vs text color) */
        /* Labels for widgets */
        .stSelectbox label p, .stNumberInput label p, .stRadio > label p {
            color: #1A1A1A !important;
            font-weight: 600 !important;
        }

        /* Input field backgrounds */
        .stSelectbox div[data-baseweb="select"] > div, 
        .stNumberInput input,
        .stTextInput input {
            background-color: #FFFFFF !important;
            color: #1A1A1A !important;
            border: 1px solid #D4CCB8 !important;
            border-radius: 8px;
        }
        
        /* Dropdown popover list */
        div[data-baseweb="popover"] {
            background-color: #FFFFFF !important;
        }
        div[data-baseweb="popover"] ul li {
            color: #1A1A1A !important;
            background-color: #FFFFFF !important;
        }
        /* Highlighted/Hovered item in dropdown */
        div[data-baseweb="popover"] ul li:hover {
            background-color: var(--primary-green) !important;
            color: #FFFFFF !important;
        }

        /* Radio option text */
        div.stRadio div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p {
            color: #1A1A1A !important;
        }

        /* Sidebar explicit radio override: makes navigation visible against dark bg */
        [data-testid="stSidebar"] div.stRadio div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p {
            color: #EAE4D3 !important;
            font-size: 1.05rem;
        }
        
        /* Selectbox selected text and icon */
        div[data-baseweb="select"] span {
            color: #1A1A1A !important;
        }

        /* Divider line */
        .section-divider {
            border: none;
            border-top: 1px solid #D4CCB8;
            margin: 1.5rem 0;
        }

        </style>
    """, unsafe_allow_html=True)

def format_currency(amount):
    return f"₹ {amount:,.0f}"

def styled_metric(label, value, icon=""):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">{icon} {label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)
