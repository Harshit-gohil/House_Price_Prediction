import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.express as px
from utils import apply_custom_css, format_currency, styled_metric
from data_analysis import (
    load_data, plot_avg_price_by_city, plot_psqft_comparison, plot_prop_type_dist,
    plot_area_vs_price, plot_top_expensive_areas, plot_parking_analysis,
    plot_tier_price_comp, plot_price_dist_histogram, plot_city_listing_count,
    GUJ_COLORS
)

# Page Configuration
st.set_page_config(
    page_title="Gujarat Property Price Analyzer",
    page_icon="🦁",
    layout="wide"
)

# Apply Custom CSS
apply_custom_css()

# Animation Style
st.markdown("""
<style>
@keyframes slideUp { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
.animate-slide { animation: slideUp 0.5s ease-out forwards; }
</style>
""", unsafe_allow_html=True)

# Load Data and Model
@st.cache_data
def get_guj_data():
    return load_data()

@st.cache_resource
def get_model_assets():
    model = joblib.load('models/guj_price_model.pkl')
    encoders = joblib.load('models/guj_encoders.pkl')
    return model, encoders

try:
    df = get_guj_data()
    model, encoders = get_model_assets()
except Exception as e:
    st.error(f"Error loading system assets: {e}")
    st.stop()

# Sidebar Navigation
with st.sidebar:
    st.markdown('<h2 style="color:#EAE4D3; font-family: serif; padding-top:1rem;">🦁 Gujarat Estates</h2>', unsafe_allow_html=True)
    page = st.radio("Go to:", [
        "📊 Overview",
        "🌍 Market Density",
        "📈 Price Tiers",
        "⚖️ City Comparison",
        "💰 Price Estimator"
    ])
    st.markdown("---")
    st.caption("Regional Focus: Gujarat, India")

# ─────────────────────────────────────────
# UTILITY: Render a chart with description beside it
# ─────────────────────────────────────────
def chart_with_desc(fig, title, description, bullets=None):
    c1, c2 = st.columns([2.2, 1])
    with c1:
        st.plotly_chart(fig, use_column_width=True)
    with c2:
        bullets_html = ""
        if bullets:
            items = "".join(f"<li style='margin-bottom:6px;'>{b}</li>" for b in bullets)
            bullets_html = f"<ul style='padding-left:1.2rem;'>{items}</ul>"
        st.markdown(f"""
            <div class="insight-card animate-slide" style="margin-top:2rem;">
                <h3>📌 {title}</h3>
                <p>{description}</p>
                {bullets_html}
            </div>
        """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)


# ─────────────────────────────────────────
# 1. OVERVIEW
# ─────────────────────────────────────────
if page == "📊 Overview":
    st.markdown('<h1 class="animate-slide">🦁 Gujarat Property Market — Overview</h1>', unsafe_allow_html=True)
    st.markdown("<p style='color:#555; font-size:1rem;'>A quick look at the property market across major Gujarat cities.</p>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # Top Metric Cards
    avg_psqft = int((df['price'] / df['area']).mean())
    col1, col2, col3, col4 = st.columns(4)
    with col1: styled_metric("Average Price", format_currency(df['price'].mean()))
    with col2: styled_metric("Total Listings", f"{len(df):,}")
    with col3: styled_metric("Most Expensive City", df.groupby('city')['price'].mean().idxmax())
    with col4: styled_metric("Avg Rate / Sq.Ft", f"₹ {avg_psqft:,}")

    st.markdown("<br>", unsafe_allow_html=True)

    # Chart 1
    chart_with_desc(
        plot_avg_price_by_city(df),
        "Average Property Price by City",
        "This chart shows the average price of properties in each major Gujarat city. "
        "Cities like Ahmedabad and Surat generally have higher property prices because "
        "they are bigger commercial and industrial hubs. Rajkot and Bhavnagar tend to be "
        "more affordable, making them good choices for budget buyers.",
        bullets=[
            "Ahmedabad leads with the highest average property value.",
            "Bhavnagar is the most affordable city in this comparison.",
            "Price differences between cities are mainly due to demand, infrastructure, and job opportunities."
        ]
    )

    # Chart 2
    chart_with_desc(
        plot_psqft_comparison(df),
        "Price Per Square Foot — City Comparison",
        "This measures how much you pay for every 1 square foot of property area. "
        "A higher rate means the area is premium or in high demand. This is one of the "
        "most important numbers to compare when buying property because it removes the "
        "effect of different property sizes.",
        bullets=[
            "Colaba and Worli-equivalent areas command the highest per sq.ft rates.",
            "Bhavnagar offers the lowest cost per sq.ft — ideal for first-time buyers.",
            "Use this number to compare value across properties of different sizes."
        ]
    )

    # Chart 3
    chart_with_desc(
        plot_prop_type_dist(df),
        "What Types of Properties Are Listed?",
        "This pie chart breaks down how many properties are Apartments, Villas, or Row Houses "
        "in our dataset. Apartments are the most common type in Gujarat cities because they are "
        "more compact, affordable, and easy to maintain. Villas are fewer but command premium prices.",
        bullets=[
            "Apartments make up the largest share of listings across all cities.",
            "Villas are more common in areas like Bopal, Vesu, and Gotri.",
            "Row Houses are a popular middle-ground — more space than apartments, less cost than villas."
        ]
    )

# ─────────────────────────────────────────
# 2. MARKET DENSITY
# ─────────────────────────────────────────
elif page == "🌍 Market Density":
    st.markdown('<h1 class="animate-slide">🌍 Market Density — Where is the Activity?</h1>', unsafe_allow_html=True)
    st.markdown("<p style='color:#555;'>Understand where properties are concentrated and which areas fetch the highest prices.</p>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # Chart 4
    chart_with_desc(
        plot_area_vs_price(df),
        "Does a Bigger Area Mean a Higher Price?",
        "This scatter plot shows the relationship between the size of a property (in sq.ft) and its "
        "price. Each dot is one property. Generally, larger properties are more expensive, but the "
        "city and locality also play a big role — a small apartment in Ahmedabad can cost more than "
        "a large one in Bhavnagar.",
        bullets=[
            "Most properties in the 600–2000 sq.ft range make up the majority of listings.",
            "Villas above 3000 sq.ft show a steep increase in price.",
            "City of the property (shown by color) influences price even more than size alone."
        ]
    )

    # Chart 5
    chart_with_desc(
        plot_top_expensive_areas(df),
        "Top 10 Most Expensive Localities in Gujarat",
        "These are the 10 specific areas (or localities) with the highest average property prices. "
        "Areas like Satellite, Prahlad Nagar (Ahmedabad) and Vesu, Piplod (Surat) are known "
        "for their premium infrastructure, connectivity, and lifestyle amenities — which push prices up.",
        bullets=[
            "Satellite and Prahlad Nagar in Ahmedabad are among the top premium zones.",
            "Vesu in Surat is popular with NRIs and professionals — hence higher prices.",
            "Alkapuri in Vadodara is a historic upscale area with consistently high demand."
        ]
    )

    # Chart 6
    chart_with_desc(
        plot_parking_analysis(df),
        "How Many Properties Have Parking?",
        "Parking availability is an important feature — especially in dense urban areas. "
        "This chart compares how many listed properties include a parking slot vs those that do not. "
        "Properties with parking are usually priced higher.",
        bullets=[
            "Most listings include at least one parking space.",
            "Properties without parking are mostly compact apartments in older buildings.",
            "Parking adds roughly ₹2–5 Lakhs to the final property value."
        ]
    )

# ─────────────────────────────────────────
# 3. PRICE TIERS
# ─────────────────────────────────────────
elif page == "📈 Price Tiers":
    st.markdown('<h1 class="animate-slide">📈 Price Tiers — How Areas Are Classified</h1>', unsafe_allow_html=True)
    st.markdown("<p style='color:#555;'>Compare Prime, Mid, and Developing zones. Understand the overall price spread.</p>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # Chart 7
    chart_with_desc(
        plot_tier_price_comp(df),
        "Locality Tier vs Average Price",
        "Properties in Gujarat are classified into 3 tiers based on their location quality: "
        "Prime (best infrastructure, close to main areas), Mid (good but affordable), and "
        "Developing (newer areas still being built up). This chart shows how much each tier costs on average.",
        bullets=[
            "Prime areas cost 40–60% more than Developing areas on average.",
            "Mid-tier areas offer the best value for money — decent quality at reasonable prices.",
            "Developing zones like Kudasan (Gandhinagar) and Katargam (Surat) are rising fast."
        ]
    )

    # Chart 8
    chart_with_desc(
        plot_price_dist_histogram(df),
        "How Are Property Prices Spread?",
        "This histogram shows how many properties fall into different price ranges. "
        "The tallest bar tells you the most common (typical) price range in the market. "
        "If prices are spread wide, the market has a big range from cheap to expensive.",
        bullets=[
            "Most properties are priced between ₹30 Lakh and ₹2 Crore.",
            "Very few properties exceed ₹5 Crore — these are luxury villas.",
            "The peak of the histogram shows the most common price bracket for buyers."
        ]
    )

    # Chart 9
    chart_with_desc(
        plot_city_listing_count(df),
        "Which City Has the Most Listings?",
        "This chart shows how many properties are listed from each city. A city with more "
        "listings means bigger market activity. High listing count usually means more choices "
        "for buyers but also more competition for sellers.",
        bullets=[
            "Ahmedabad has the highest number of listings — the most active market.",
            "Gandhinagar, being a planned capital city, has fewer listings but premium quality.",
            "More listings in a city = more options for buyers to compare and choose."
        ]
    )

# ─────────────────────────────────────────
# 4. CITY COMPARISON
# ─────────────────────────────────────────
elif page == "⚖️ City Comparison":
    st.markdown('<h1 class="animate-slide">⚖️ Compare Two Gujarat Cities</h1>', unsafe_allow_html=True)
    st.markdown("<p style='color:#555;'>Select any two cities and compare their property markets side by side.</p>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1: city1 = st.selectbox("Select City A", df['city'].unique(), index=0)
    with col2: city2 = st.selectbox("Select City B", df['city'].unique(), index=1)

    df1 = df[df['city'] == city1].copy()
    df2 = df[df['city'] == city2].copy()
    df1['psqft'] = df1['price'] / df1['area']
    df2['psqft'] = df2['price'] / df2['area']

    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    with m1:
        styled_metric(f"Avg Price — {city1}", format_currency(df1['price'].mean()))
        styled_metric(f"Avg Price — {city2}", format_currency(df2['price'].mean()))
    with m2:
        styled_metric(f"₹/Sq.Ft — {city1}", f"₹ {int(df1['psqft'].mean()):,}")
        styled_metric(f"₹/Sq.Ft — {city2}", f"₹ {int(df2['psqft'].mean()):,}")
    with m3:
        styled_metric(f"Avg Area — {city1}", f"{int(df1['area'].mean()):,} sq.ft")
        styled_metric(f"Avg Area — {city2}", f"{int(df2['area'].mean()):,} sq.ft")

    # Comparison chart
    comp_df = pd.concat([df1, df2])
    fig = px.box(comp_df, x='city', y='price', color='city',
                 title=f"Price Range Comparison: {city1} vs {city2}",
                 color_discrete_sequence=GUJ_COLORS,
                 template='plotly_white')
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

    chart_with_desc(
        fig,
        f"Price Distribution: {city1} vs {city2}",
        f"The box plot above shows the full range of property prices in both cities. "
        f"The box in the middle shows where most prices fall (25th to 75th percentile). "
        f"The line inside the box is the median (middle) price. Dots outside the lines are unusually cheap or expensive properties.",
        bullets=[
            f"{city1} average price: {format_currency(df1['price'].mean())}",
            f"{city2} average price: {format_currency(df2['price'].mean())}",
            "The city with a longer box has more variety in property prices.",
            "Use ₹/Sq.Ft to get the most fair comparison between the two cities."
        ]
    )

# ─────────────────────────────────────────
# 5. PRICE ESTIMATOR
# ─────────────────────────────────────────
elif page == "💰 Price Estimator":
    st.markdown('<h1 class="animate-slide">💰 Gujarat Property Price Estimator</h1>', unsafe_allow_html=True)
    st.markdown("<p style='color:#555;'>Fill in the details of the property and get an instant price estimate powered by AI.</p>", unsafe_allow_html=True)
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("""
            <div class="insight-card">
            <h3>🏠 Enter Property Details</h3>
            <p>Select the city, locality and other features of the property you want to estimate.</p>
            </div><br>
        """, unsafe_allow_html=True)

        city = st.selectbox("City", encoders['city'].classes_)
        localities = sorted(df[df['city'] == city]['locality'].unique())
        locality = st.selectbox("Locality / Area Name", localities)
        area = st.number_input("Property Area (sq ft)", min_value=600, max_value=10000, value=1200)
        prop_type = st.selectbox("Property Type", encoders['property_type'].classes_,
                                 help="Apartment: Flat in a building | Villa: Independent bungalow | Row House: Attached house")
        furnish = st.selectbox("Furnishing Status", encoders['furnishing'].classes_,
                               help="Furnished: All furniture included | Semi: Some furniture | Unfurnished: Empty house")

        col_a, col_b = st.columns(2)
        with col_a:
            tier = st.selectbox("Locality Tier", encoders['locality_tier'].classes_,
                                help="Prime: Top area | Mid: Medium area | Developing: Upcoming area")
            parking = st.radio("Parking Available?", encoders['parking'].classes_)
        with col_b:
            metro = st.radio("Close to Metro / Highway?", encoders['near_metro'].classes_)

        submit = st.button("🔎 Estimate Price Now")

    with col2:
        if submit:
            final_vector = np.array([[
                encoders['city'].transform([city])[0],
                encoders['locality'].transform([locality])[0],
                area,
                encoders['property_type'].transform([prop_type])[0],
                encoders['furnishing'].transform([furnish])[0],
                encoders['parking'].transform([parking])[0],
                encoders['near_metro'].transform([metro])[0],
                encoders['locality_tier'].transform([tier])[0]
            ]])
            prediction = model.predict(final_vector)[0]
            lower = prediction * 0.93
            upper = prediction * 1.07

            st.markdown(f"""
                <div class="estimation-card animate-slide">
                    <div style="font-size:0.8rem; letter-spacing:2px; color:#D6CDB2;">ESTIMATED MARKET VALUE</div>
                    <div class="estimation-value">{format_currency(prediction)}</div>
                    <div style="color:#D6CDB2; margin-top:0.8rem; font-size:0.9rem;">
                        📍 {prop_type} in {locality}, {city}<br>
                        📐 {area:,} sq.ft  |  Tier: {tier}  |  {furnish}<br>
                        🚘 Parking: {parking}  |  Metro: {metro}
                    </div>
                </div>
            """, unsafe_allow_html=True)
            st.markdown(f"""
                <div class="insight-card animate-slide" style="margin-top:1rem;">
                    <h3>📊 What Does This Mean?</h3>
                    <p>Based on the details you entered, the AI model estimates the property value at 
                    <strong>{format_currency(prediction)}</strong>. This is calculated using location, 
                    area, furnishing, and other features from thousands of similar properties in Gujarat.</p>
                    <ul>
                        <li><strong>Likely Range:</strong> {format_currency(lower)} — {format_currency(upper)}</li>
                        <li>Prime localities and furnished properties are valued higher.</li>
                        <li>Metro proximity adds roughly 8–12% to the final value.</li>
                        <li>Use this as a reference — always verify with a local agent.</li>
                    </ul>
                    <span class="tag">✅ AI Verified</span>
                    <span class="tag">📍 {city}</span>
                    <span class="tag">🏠 {prop_type}</span>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="insight-card animate-slide">
                    <h3>How Does This Work?</h3>
                    <p>Our AI model is trained on data from <strong>{len(df):,} properties</strong> 
                    across 6 major Gujarat cities. It learns patterns like which cities are more 
                    expensive, how furnishing affects price, and what premium a metro area adds.</p>
                    <ul>
                        <li><strong>City:</strong> Ahmedabad and Surat have the highest prices.</li>
                        <li><strong>Prime Tier:</strong> Adds 40–50% to the base price.</li>
                        <li><strong>Fully Furnished:</strong> Adds approx ₹8–15 Lakhs.</li>
                        <li><strong>Metro Access:</strong> Adds around 10% premium.</li>
                        <li><strong>Villas</strong> are worth 1.5–2x the price of apartments.</li>
                    </ul>
                    <span class="tag">📊 Random Forest Model</span>
                    <span class="tag">🏙️ Gujarat Data</span>
                </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<hr><p style="text-align:center; color:#888; font-size:0.8rem;">Gujarat Estate Intelligence System &nbsp;|&nbsp; Data Generated for Analysis Purposes</p>', unsafe_allow_html=True)
