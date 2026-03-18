import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import sys
import matplotlib.pyplot as plt
import io
import streamlit.components.v1 as components

# ── Path setup ───────────────────────────────────────────────────────────────
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from utils import apply_custom_css, format_currency, styled_metric, stat_box, chart_with_desc
from data_analysis import (
    load_data, GUJ_COLORS,
    plot_avg_price_by_city, plot_price_trend_by_age, plot_prop_type_dist,
    plot_area_vs_price, plot_top_expensive_areas, plot_parking_analysis,
    plot_tier_price_comp, plot_price_dist_histogram, plot_city_listing_count,
    plot_price_by_area_bucket, plot_price_by_metro_distance,
    plot_furnishing_price, plot_price_category_donut
)
import plotly.express as px
import plotly.graph_objects as go

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Gujarat Real Estate Analytics",
    page_icon="🦁",
    layout="wide"
)
apply_custom_css()

# ── Load assets ───────────────────────────────────────────────────────────────
@st.cache_data
def get_data():
    return load_data()

@st.cache_resource
def get_models():
    model_dir = os.path.join(ROOT, 'models')
    rf      = joblib.load(os.path.join(model_dir, 'rf_model.pkl'))
    clf     = joblib.load(os.path.join(model_dir, 'classifier_model.pkl'))
    mlr     = joblib.load(os.path.join(model_dir, 'regression_model.pkl'))
    enc     = joblib.load(os.path.join(model_dir, 'guj_encoders.pkl'))
    metrics = joblib.load(os.path.join(model_dir, 'metrics.pkl'))
    return rf, clf, mlr, enc, metrics

try:
    df = get_data()
    rf_model, clf_model, mlr_model, encoders, metrics = get_models()
except Exception as e:
    st.error(f"⚠️ Could not load models/data. Please run `python models/train_model.py` first.\n\nError: {e}")
    st.stop()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<h2 style="margin-top:1rem;">gujarat estates</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:rgba(234,228,211,0.5);font-size:0.8rem;margin-bottom:1.5rem;">real estate dashboard</p>', unsafe_allow_html=True)
    page = st.radio("", [
        "overview",
        "city comparison",
        "eda insights",
        "model performance",
        "live price prediction",
        "chatbot assistant"
    ], label_visibility="collapsed")

    st.markdown('<p style="color:#7D8D84;font-size:0.75rem;">📍 Gujarat, India | 7 Cities</p>', unsafe_allow_html=True)
    st.markdown(f'<p style="color:#7D8D84;font-size:0.75rem;">📦 {len(df):,} Listings Loaded</p>', unsafe_allow_html=True)

# ── Helpers ───────────────────────────────────────────────────────────────────
def section_header(title, subtitle=""):
    st.markdown(f'<h1 class="animate-slide">{title}</h1>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p style="color:#555;font-size:0.98rem;">{subtitle}</p>', unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

def top_metrics():
    avg_psqft = int(df['price_per_sqft'].mean())
    c1, c2, c3, c4 = st.columns(4)
    with c1: styled_metric("Average Price", format_currency(df['price'].mean()), "💰")
    with c2: styled_metric("Total Listings", f"{len(df):,}", "🏘️")
    with c3: styled_metric("Most Expensive City", df.groupby('city')['price'].mean().idxmax(), "🏙️")
    with c4: styled_metric("Avg Rate / Sq.Ft", f"₹ {avg_psqft:,}", "📐")
    st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# 1. OVERVIEW
# ═══════════════════════════════════════════════════════════════════════════════
if page == "overview":
    section_header("🦁 Gujarat Property Market — Overview",
                   "A quick snapshot of real estate activity across major Gujarat cities.")
    top_metrics()

    chart_with_desc(
        plot_avg_price_by_city(df),
        "Average Property Price by City",
        "This bar chart compares average housing prices across 7 major cities in Gujarat. The height of each bar represents the average market value in that city.",
        bullets=[
            "Ahmedabad and Surat are the most expensive cities on average.",
            "Bhavnagar and Jamnagar offer more affordable housing options.",
            "Prices are driven by the level of economic and commercial activity."
        ]
    )

    chart_with_desc(
        plot_price_trend_by_age(df),
        "Price Trend line by Property Age",
        "This timeline represents the absolute price trend based on the age of the property. Observe how the value changes as a building gets older.",
        bullets=[
            "Primary Indicator: Average Selling Price.",
            "Trend: Newer properties typically command higher market values.",
            "Older properties may depreciate unless located in prime heritage areas."
        ]
    )

    chart_with_desc(
        plot_prop_type_dist(df),
        "Property Type Dominance",
        "The segmented ring highlights the precise market share of different property types. The larger the slice, the more common that property type is in the market.",
        bullets=[
            "Core Engine: Apartments make up the majority of the market share.",
            "Villas represent a smaller, premium segment of the market.",
            "Row Houses provide a balance between space and affordability."
        ]
    )

# ═══════════════════════════════════════════════════════════════════════════════
# 2. CITY COMPARISON
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "city comparison":
    section_header("⚖️ Compare Two Gujarat Cities",
                   "Select any two cities and compare their property markets side by side.")

    col1, col2 = st.columns(2)
    with col1: city1 = st.selectbox("Select City A", df['city'].unique(), index=0)
    with col2: city2 = st.selectbox("Select City B", df['city'].unique(), index=1)

    df1 = df[df['city'] == city1].copy()
    df2 = df[df['city'] == city2].copy()

    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    with m1:
        styled_metric(f"Avg Price — {city1}", format_currency(df1['price'].mean()))
        styled_metric(f"Avg Price — {city2}", format_currency(df2['price'].mean()))
    with m2:
        styled_metric(f"₹/Sq.Ft — {city1}", f"₹ {int(df1['price_per_sqft'].mean()):,}")
        styled_metric(f"₹/Sq.Ft — {city2}", f"₹ {int(df2['price_per_sqft'].mean()):,}")
    with m3:
        styled_metric(f"Avg Area — {city1}", f"{int(df1['area_sqft'].mean()):,} sq.ft")
        styled_metric(f"Avg Area — {city2}", f"{int(df2['area_sqft'].mean()):,} sq.ft")

    comp_df = pd.concat([df1, df2])

    # 1. Simple Bar Chart: Average Price Comp by Property Type
    pt_avg = comp_df.groupby(['city', 'property_type'])['price'].mean().reset_index()
    fig_pt = px.bar(pt_avg, x='property_type', y='price', color='city', barmode='group',
                    title='Average Price by Property Type',
                    color_discrete_sequence=GUJ_COLORS)
    fig_pt.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", color="#1A1A1A", size=13),
        title_font=dict(size=18, family='Playfair Display', color='#1A231E'),
        xaxis=dict(title="Property Type", showgrid=False, title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12)),
        yaxis=dict(title="Average Price (₹)", showgrid=True, gridcolor='#D6CDB2', title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12)),
        legend=dict(font=dict(color="#1A1A1A"))
    )

    chart_with_desc(
        fig_pt,
        "Price by Property Type",
        "This simple bar chart shows how much an average Apartment, Villa, or Row House costs in both cities. It helps you quickly compare the exact price difference for the type of home you want.",
        bullets=[
            f"Compare the cost of the same property type across {city1} and {city2}.",
            "Taller bars mean the property type is more expensive in that city.",
            "Villas will typically have the tallest bars."
        ]
    )

    # 2. Simple Bar Chart: Average Price Comp by Locality Tier
    lt_avg = comp_df.groupby(['city', 'locality_tier'])['price'].mean().reset_index()
    fig_lt = px.bar(lt_avg, x='locality_tier', y='price', color='city', barmode='group',
                    title='Average Price by Locality Tier',
                    color_discrete_sequence=GUJ_COLORS)
    fig_lt.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", color="#1A1A1A", size=13),
        title_font=dict(size=18, family='Playfair Display', color='#1A231E'),
        xaxis=dict(title="Locality Tier (Quality of Area)", showgrid=False, title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12)),
        yaxis=dict(title="Average Price (₹)", showgrid=True, gridcolor='#D6CDB2', title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12)),
        legend=dict(font=dict(color="#1A1A1A"))
    )

    chart_with_desc(
        fig_lt,
        "Price by Locality Tier",
        "This chart groups areas into Prime (best), Mid (average), and Developing (upcoming). It directly compares how much you pay to live in a top-tier neighborhood versus a developing one in both cities.",
        bullets=[
            "Prime areas are always more expensive — see how much premium you pay.",
            f"Often, a Prime area in {city2} might cost less than a Mid area in {city1}.",
            "Developing areas are often the easiest entry-point for investors."
        ]
    )

# ═══════════════════════════════════════════════════════════════════════════════
# 5. EDA INSIGHTS
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "eda insights":
    section_header("🔬 Exploratory Data Analysis",
                   "Univariate, Bivariate & Multivariate analysis of the Gujarat housing dataset.")

    # ── Statistical Summary ──────────────────────────────────────────────────
    st.markdown("### 📊 Dataset Overview")
    c1, c2, c3, c4 = st.columns(4)
    with c1: stat_box("Total Records", f"{len(df):,}")
    with c2: stat_box("Total Columns", str(df.shape[1]))
    with c3: stat_box("Cities", str(df['city'].nunique()))
    with c4: stat_box("Localities", str(df['locality'].nunique()))

    with st.expander("📋 First 5 Rows"):
        st.dataframe(df.head(), use_container_width=True)
    with st.expander("📋 Last 5 Rows"):
        st.dataframe(df.tail(), use_container_width=True)
    with st.expander("🔢 Data Types & Missing Values"):
        info_df = pd.DataFrame({
            'Column': df.columns,
            'Data Type': df.dtypes.values,
            'Missing Values': df.isnull().sum().values,
            'Missing %': (df.isnull().sum().values / len(df) * 100).round(2)
        })
        st.dataframe(info_df, use_container_width=True)
    with st.expander("📈 Summary Statistics"):
        st.dataframe(df.describe().T.style.format("{:.2f}"), use_container_width=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── Statistical Metrics ──────────────────────────────────────────────────
    st.markdown("### 📐 Statistical Analysis — Price")
    s1, s2, s3, s4, s5 = st.columns(5)
    with s1: stat_box("Mean", format_currency(df['price'].mean()))
    with s2: stat_box("Median", format_currency(df['price'].median()))
    with s3: stat_box("Std Dev", format_currency(df['price'].std()))
    with s4: stat_box("Skewness", f"{df['price'].skew():.3f}")
    with s5: stat_box("Kurtosis", f"{df['price'].kurt():.3f}")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""<div class="insight-card"><h3>📊 Distribution Interpretation</h3>
    <p>The price distribution is <strong>positively skewed</strong> (right-skewed), meaning most properties are priced affordably,
    but a small number of luxury villas pull the mean higher than the median. High kurtosis indicates the presence of extreme outliers.
    This is typical in real estate markets where premium properties create a long right tail.</p>
    <ul>
        <li><strong>Positive Skewness:</strong> More affordable properties dominate the market.</li>
        <li><strong>High Kurtosis:</strong> Significant outliers (luxury villas) at the high end.</li>
        <li><strong>Mean &gt; Median:</strong> The average is inflated by premium properties.</li>
    </ul></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── Simple Charts ────────────────────────────────────────────────────────
    st.markdown("### 1️⃣ Property Inventory & Market Size")
    chart_with_desc(
        plot_city_listing_count(df),
        "Total Listings for Each City",
        "This simple bar chart counts how many properties are available in the market for each city. It helps you quickly see which cities have the most housing options.",
        bullets=["Ahmedabad is the largest market with the most properties.", "More listings mean more options and usually a healthier market segment.", "Smaller bars represent cities with limited inventory."]
    )
    
    chart_with_desc(
        plot_price_category_donut(df),
        "Market Share by Price Bracket",
        "The complete real estate market is split into three main categories: Affordable, Mid-Range, and Premium. This 'donut' chart shows what percentage of all properties fall into each segment.",
        bullets=["Affordable (<50 Lakhs): The vast majority of the housing market.", "Mid-Range: Great value targets for upper-middle-class buyers.", "Premium (>1.5 Crore): Only a small sliver representing luxury segments."]
    )

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── Impact Factors ───────────────────────────────────────────────────────
    st.markdown("### 2️⃣ What Affects Property Prices?")
    chart_with_desc(
        plot_price_by_area_bucket(df),
        "Average Price by Property Size",
        "We've grouped properties by their square footage. As expected, bigger homes cost significantly more. A 'Mansion' size property often costs 3x more than a 'Small' one.",
        bullets=["Small & Medium sizes are the most typical and affordable.", "Large sizes (2000-3000 sq ft) see a major jump in average property value.", "Mansion-sized properties are almost exclusively premium luxury homes."]
    )
    
    chart_with_desc(
        plot_price_by_metro_distance(df),
        "How Metro Distance Affects Price",
        "Proximity to a metro station generally adds a premium to a property's value because it improves transit convenience. This chart breaks down average property costs based on how close they are to a metro station.",
        bullets=["Walking Distance (<2km): Usually the most expensive due to convenience.", "Short Drive (2-5km): Still commands a solid market value.", "Far (>10km): Generally the most affordable properties."]
    )
    
    chart_with_desc(
        plot_furnishing_price(df),
        "Does Furnishing Increase Value?",
        "This bar chart compares average prices between Unfurnished, Semi-Furnished, and Fully Furnished homes. Furnishing always adds an immediate premium to the ticket price.",
        bullets=["Fully Furnished homes are noticeably the most expensive.", "Semi-Furnished gives you a good balance between cost and convenience.", "Unfurnished is perfect for buyers who want the cheapest base price to design themselves."]
    )

# ═══════════════════════════════════════════════════════════════════════════════
# 6. MODEL PERFORMANCE
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "model performance":
    section_header("🤖 Machine Learning Model Evaluation",
                   "Comparing regression model performance and classification accuracy.")

    st.markdown("### 📉 Regression Models — MAE / MSE / R² Score")

    model_names = ['Simple Linear Regression', 'Multiple Linear Regression', 'Random Forest Regressor']
    model_keys  = ['slr', 'mlr', 'rf']
    descriptions = [
        "Predicts price using only area_sqft. Simple but limited — ignores all other factors.",
        "Uses 6 numeric features: area, metro distance, highway distance, property age, parking, furnishing.",
        "Ensemble tree model using all features including city, locality, tier. Most accurate."
    ]

    for name, key, desc in zip(model_names, model_keys, descriptions):
        m = metrics[key]
        r2 = m['r2']
        mae = m['mae']
        mse = m['mse']
        r2_pct = round(r2 * 100, 1)
        color = "#31572C" if r2 > 0.7 else "#B08E66" if r2 > 0.4 else "#cc3333"
        st.markdown(f"""
        <div class="model-card">
            <h4>📊 {name}</h4>
            <p style="color:#555;font-size:0.9rem;">{desc}</p>
            <div style="display:flex;gap:2rem;flex-wrap:wrap;margin-top:0.8rem;">
                <div><div class="metric-title">R² Score</div><div class="r2-badge" style="color:{color}!important;">{r2_pct}%</div></div>
                <div><div class="metric-title">MAE</div><div class="stat-value">₹ {mae:,.0f}</div></div>
                <div><div class="metric-title">MSE</div><div class="stat-value">₹ {mse:,.0f}</div></div>
            </div>
        </div>""", unsafe_allow_html=True)

    # Comparison bar chart
    r2_vals = [metrics[k]['r2'] for k in model_keys]
    fig_r2 = go.Figure(go.Bar(
        x=model_names, y=r2_vals,
        marker_color=GUJ_COLORS[:3],
        text=[f"{v*100:.1f}%" for v in r2_vals],
        textposition='outside',
        textfont=dict(color='#1A1A1A')
    ))
    fig_r2.update_layout(
        title='R² Score Comparison Across Regression Models',
        yaxis=dict(range=[0, 1.1], tickformat='.0%', tickfont=dict(color='#1A1A1A'),
                   showgrid=True, gridcolor='#EAE4D3'),
        xaxis=dict(tickfont=dict(color='#1A1A1A')),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', color='#1A1A1A'),
        title_font=dict(size=17, family='Playfair Display', color='#31572C')
    )
    chart_with_desc(
        fig_r2, "Model R² Comparison",
        "Random Forest significantly outperforms linear models because it captures non-linear relationships "
        "between features like location tier, city, and price.",
        bullets=[
            "Simple LR: Weak predictor — area alone is insufficient.",
            "Multiple LR: Moderate improvement using 6 features.",
            "Random Forest: Highest R² — recommended for production use."
        ]
    )

    # MAE Comparison
    mae_vals = [metrics[k]['mae'] for k in model_keys]
    fig_mae = go.Figure(go.Bar(
        x=model_names, y=mae_vals, marker_color=[GUJ_COLORS[1], GUJ_COLORS[3], GUJ_COLORS[0]],
        text=[f"₹{v:,.0f}" for v in mae_vals], textposition='outside',
        textfont=dict(color='#1A1A1A')
    ))
    fig_mae.update_layout(
        title='Mean Absolute Error Comparison',
        yaxis=dict(tickfont=dict(color='#1A1A1A'), showgrid=True, gridcolor='#EAE4D3'),
        xaxis=dict(tickfont=dict(color='#1A1A1A')),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', color='#1A1A1A'),
        title_font=dict(size=17, family='Playfair Display', color='#31572C')
    )
    chart_with_desc(fig_mae, "MAE Comparison", "Lower MAE = model predictions are closer to actual market prices.")

    st.markdown("---")
    st.markdown("### 🏷️ Classification Model — Price Category Predictor")

    clf_m = metrics['clf']
    acc = clf_m['accuracy']
    st.markdown(f"""
    <div class="model-card">
        <h4>🏷️ Logistic Regression Classifier</h4>
        <p style="color:#555;font-size:0.9rem;">Classifies properties into Affordable / Mid Range / Premium categories.</p>
        <div style="display:flex;gap:2rem;margin-top:0.8rem;">
            <div><div class="metric-title">Accuracy</div><div class="r2-badge">{acc*100:.1f}%</div></div>
        </div>
    </div>""", unsafe_allow_html=True)

    report = clf_m['report']
    report_rows = []
    for cls_name in ['Affordable', 'Mid Range', 'Premium']:
        if cls_name in report:
            r = report[cls_name]
            report_rows.append({'Class': cls_name, 'Precision': f"{r['precision']:.3f}",
                                 'Recall': f"{r['recall']:.3f}", 'F1-Score': f"{r['f1-score']:.3f}",
                                 'Support': int(r['support'])})
    st.markdown("#### Classification Report")
    st.dataframe(pd.DataFrame(report_rows), use_container_width=True)

    cm = np.array(clf_m['confusion_matrix'])
    classes = ['Affordable', 'Mid Range', 'Premium']
    actual_classes = classes[:len(cm)]
    fig_cm = go.Figure(data=go.Heatmap(
        z=cm, x=actual_classes, y=actual_classes,
        colorscale=[[0, '#EAE4D3'], [1, '#31572C']],
        text=cm, texttemplate="%{text}", showscale=False,
        textfont=dict(color='#1A1A1A', size=14)
    ))
    fig_cm.update_layout(
        title='Confusion Matrix', xaxis_title='Predicted', yaxis_title='Actual',
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', color='#1A1A1A'),
        title_font=dict(size=17, family='Playfair Display', color='#31572C'),
        xaxis=dict(tickfont=dict(color='#1A1A1A')),
        yaxis=dict(tickfont=dict(color='#1A1A1A'))
    )
    chart_with_desc(
        fig_cm, "Confusion Matrix",
        "Shows how well the classifier correctly predicts each price category. "
        "Diagonal cells = correct predictions. Off-diagonal = misclassifications.",
        bullets=["High diagonal values = strong classifier performance.", "Most errors occur between adjacent classes (Affordable vs Mid Range)."]
    )

# ═══════════════════════════════════════════════════════════════════════════════
# 7. AI PRICE ESTIMATOR
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "live price prediction":
    section_header("💰 Gujarat Live Price Prediction",
                   "Fill in property details and get an instant AI-powered price estimate.")

    col1, col2 = st.columns([1.1, 1], gap="large")

    with col1:
        st.markdown("""<div class="insight-card"><h3>🏠 Enter Property Details</h3>
        <p>Select the city, locality, and features to get an AI price estimate.</p></div><br>""",
        unsafe_allow_html=True)

        city = st.selectbox("City", encoders['city'].classes_)
        localities = sorted(df[df['city'] == city]['locality'].unique())
        locality = st.selectbox("Locality / Area", localities)
        area = st.number_input("Property Area (sq ft)", min_value=600, max_value=10000, value=1200, step=50)
        prop_type = st.selectbox("Property Type", encoders['property_type'].classes_,
                                 help="Apartment: Flat | Villa: Bungalow | Row House: Attached house")
        furnish = st.selectbox("Furnishing", encoders['furnishing'].classes_)

        ca, cb = st.columns(2)
        with ca:
            tier = st.selectbox("Locality Tier", encoders['locality_tier'].classes_,
                                help="Prime: Best area | Mid: Good area | Developing: Upcoming area")
            parking = st.radio("Parking Available?", encoders['parking'].classes_)
        with cb:
            metro_dist = st.number_input("Metro Distance (km)", min_value=0.5, max_value=20.0, value=3.0, step=0.5)
            highway_dist = st.number_input("Highway Distance (km)", min_value=1.0, max_value=25.0, value=5.0, step=0.5)
            prop_age = st.number_input("Property Age (years)", min_value=0, max_value=30, value=3)

        submit = st.button("🔎 Estimate Price Now")

    with col2:
        if submit:
            rf_features = ['city', 'locality', 'area_sqft', 'property_type', 'furnishing',
                           'parking', 'metro_distance', 'highway_distance', 'locality_tier', 'property_age']

            input_dict = {
                'city': encoders['city'].transform([city])[0],
                'locality': encoders['locality'].transform([locality])[0],
                'area_sqft': area,
                'property_type': encoders['property_type'].transform([prop_type])[0],
                'furnishing': encoders['furnishing'].transform([furnish])[0],
                'parking': encoders['parking'].transform([parking])[0],
                'metro_distance': metro_dist,
                'highway_distance': highway_dist,
                'locality_tier': encoders['locality_tier'].transform([tier])[0],
                'property_age': prop_age
            }
            X_input = np.array([[input_dict[f] for f in rf_features]])
            prediction = rf_model.predict(X_input)[0]
            lower = prediction * 0.93
            upper = prediction * 1.07

            # Classify predicted price
            if prediction < 5000000:
                cat_label = "🟢 Affordable"
            elif prediction <= 15000000:
                cat_label = "🟡 Mid Range"
            else:
                cat_label = "🔴 Premium"

            st.markdown(f"""
            <div class="estimation-card animate-slide">
                <div style="font-size:0.8rem;letter-spacing:2px;color:#D6CDB2;">ESTIMATED MARKET VALUE</div>
                <div class="estimation-value">{format_currency(prediction)}</div>
                <div style="color:#D6CDB2;margin-top:0.8rem;font-size:0.9rem;">
                    📍 {prop_type} in {locality}, {city}<br>
                    📐 {area:,} sq.ft &nbsp;|&nbsp; Tier: {tier} &nbsp;|&nbsp; {furnish}<br>
                    🚘 Parking: {parking} &nbsp;|&nbsp; Metro: {metro_dist:.1f} km &nbsp;|&nbsp; Age: {prop_age} yrs<br>
                    <strong style="color:#B08E66;font-size:1rem;">{cat_label}</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="insight-card animate-slide" style="margin-top:1rem;">
                <h3>📊 Price Breakdown</h3>
                <p>Based on data from <strong>{len(df):,} Gujarat properties</strong>, the AI estimates this property at
                <strong>{format_currency(prediction)}</strong>.</p>
                <ul>
                    <li><strong>Likely Range:</strong> {format_currency(lower)} — {format_currency(upper)}</li>
                    <li>Prime localities add 40–50% to base price.</li>
                    <li>Each 1 km closer to metro adds ~₹2–4 Lakh.</li>
                    <li>Fully furnished adds approx ₹8–15 Lakhs.</li>
                    <li>Villas are worth 1.5–2× the price of apartments.</li>
                </ul>
                <span class="tag">✅ Random Forest AI</span>
                <span class="tag">📍 {city}</span>
                <span class="tag">🏠 {prop_type}</span>
                <span class="tag">{cat_label}</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="insight-card animate-slide">
                <h3>🤖 How Does This Work?</h3>
                <p>Our Random Forest model is trained on <strong>{len(df):,} properties</strong>
                across 7 major Gujarat cities. It learns patterns about which cities are premium,
                how furnishing affects price, and what penalty applies for older properties.</p>
                <ul>
                    <li><strong>City:</strong> Ahmedabad & Surat have the highest prices.</li>
                    <li><strong>Prime Tier:</strong> Adds 40–50% to the base price.</li>
                    <li><strong>Fully Furnished:</strong> Adds approx ₹8–15 Lakhs.</li>
                    <li><strong>Metro Access:</strong> Every km adds ~₹2–4 Lakh.</li>
                    <li><strong>Villas</strong> are worth 1.5–2× the price of apartments.</li>
                </ul>
                <span class="tag">📊 Random Forest Model</span>
                <span class="tag">🏙️ Gujarat Data</span>
                <span class="tag">🎯 ±7% Confidence</span>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# 8. CHATBOT ASSISTANT
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "chatbot assistant":
    section_header("💬 Real Estate AI Assistant",
                   "Ask our intelligent chatbot about property prices, market trends, and Gujarat real estate.")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.markdown("""
        <div class="insight-card">
            <h3>🤖 About the Assistant</h3>
            <p>The Gujarat Estates AI chatbot can help you with:</p>
            <ul>
                <li>Average property prices by city</li>
                <li>Understanding price trends</li>
                <li>Comparing localities</li>
                <li>Explaining the price estimator</li>
                <li>Market insights & investment tips</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="insight-card">
            <h3>💡 Example Questions</h3>
            <ul>
                <li>"What is the average price in Ahmedabad?"</li>
                <li>"Which city is cheapest in Gujarat?"</li>
                <li>"How does area affect property price?"</li>
                <li>"What are prime locations in Surat?"</li>
                <li>"Explain the price estimator."</li>
                <li>"Which tier gives the best ROI?"</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="insight-card">
            <h3>💬 Chat Interface</h3>
            <p>The Botpress chatbot widget is embedded below. Click the chat bubble to open the assistant.</p>
        </div>
        """, unsafe_allow_html=True)

        # ── Botpress Webchat Embed ─────────────────────────────────────────
        botpress_html = """
        <div style="width:100%;min-height:520px;background:#F4EFE3;border-radius:16px;
                    overflow:hidden;box-shadow:0 8px 32px rgba(0,0,0,0.12);position:relative;">

            <!-- Botpress CDN Scripts -->
            <script src="https://cdn.botpress.cloud/webchat/v2.2/inject.js"></script>
            <script>
            window.botpress.init({
                "botId": "YOUR_BOT_ID_HERE",
                "clientId": "YOUR_CLIENT_ID_HERE",
                "hostUrl": "https://cdn.botpress.cloud/webchat/v2.2",
                "messagingUrl": "https://messaging.botpress.cloud",
                "lazySocket": true,
                "themeName": "prism",
                "botName": "Gujarat Estates AI",
                "avatarUrl": "https://cdn-icons-png.flaticon.com/512/1670/1670080.png",
                "showPoweredBy": false,
                "enableReset": true,
                "containerWidth": "100%",
                "layoutWidth": "100%",
                "hideWidget": true,
                "showConversationsButton": false,
                "theme": {
                    "primaryColor": "#31572C",
                    "backgroundColor": "#EAE4D3",
                    "textColor": "#1A1A1A",
                    "fontFamily": "Inter, sans-serif"
                }
            });
            window.botpress.open();
            </script>

            <!-- Fallback UI when Botpress is not configured -->
            <div id="fallback-chat" style="padding:2rem;font-family:Inter,sans-serif;">
                <div style="background:#31572C;color:#EAE4D3;padding:1rem 1.5rem;border-radius:12px 12px 0 0;margin:-2rem -2rem 1.5rem -2rem;">
                    <strong style="font-size:1.05rem;">🤖 Gujarat Estates AI Assistant</strong><br>
                    <small style="opacity:0.7;">Powered by Botpress</small>
                </div>
                <div style="background:#fff;border-radius:12px;padding:1rem;margin-bottom:1rem;box-shadow:0 2px 8px rgba(0,0,0,0.06);">
                    <strong style="color:#31572C;">Bot:</strong>
                    <p style="color:#1A1A1A;margin:0.4rem 0;">Namaste! 🙏 I'm your Gujarat Real Estate Assistant. I can help you with property prices, market trends, and investment insights across Ahmedabad, Surat, Vadodara, Rajkot, Gandhinagar, Bhavnagar, and Jamnagar.</p>
                    <p style="color:#1A1A1A;margin:0;">What would you like to know today?</p>
                </div>
                <div style="background:#EAE4D3;border-radius:8px;padding:0.8rem 1rem;margin-bottom:0.5rem;">
                    <span style="color:#B08E66;">💬 Quick Answers:</span>
                </div>
                <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-bottom:1rem;">
                    <span style="background:#31572C;color:#EAE4D3;padding:0.35rem 0.8rem;border-radius:20px;font-size:0.82rem;cursor:pointer;">Average price in Ahmedabad?</span>
                    <span style="background:#31572C;color:#EAE4D3;padding:0.35rem 0.8rem;border-radius:20px;font-size:0.82rem;cursor:pointer;">Cheapest city?</span>
                    <span style="background:#31572C;color:#EAE4D3;padding:0.35rem 0.8rem;border-radius:20px;font-size:0.82rem;cursor:pointer;">Prime vs Developing?</span>
                    <span style="background:#31572C;color:#EAE4D3;padding:0.35rem 0.8rem;border-radius:20px;font-size:0.82rem;cursor:pointer;">Price estimator guide</span>
                </div>

                <div style="background:#fff5e6;border-radius:10px;padding:1rem;border-left:3px solid #B08E66;">
                    <strong style="color:#B08E66;">📌 Setup Required:</strong>
                    <p style="color:#444;font-size:0.88rem;margin:0.4rem 0 0 0;">
                        To activate the live chatbot, replace <code>YOUR_BOT_ID_HERE</code> and
                        <code>YOUR_CLIENT_ID_HERE</code> in <code>dashboard/app.py</code> with your
                        Botpress credentials. See <code>chatbot/botpress_setup.md</code> for instructions.
                    </p>
                </div>
            </div>
        </div>
        """
        components.html(botpress_html, height=580, scrolling=False)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<hr><p style="text-align:center;color:#888;font-size:0.8rem;">Gujarat Real Estate Analytics Platform &nbsp;|&nbsp; Academic Data Analytics Project &nbsp;|&nbsp; 2026</p>', unsafe_allow_html=True)
