import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import io

# ─── Theme ───────────────────────────────────────────────────────────────────
GUJ_COLORS = ['#1A231E', '#B08E66', '#8F7B5A', '#7D8D84', '#D6CDB2']
BG   = 'rgba(0,0,0,0)'
FONT = dict(family="Inter", color="#1A1A1A")

def clean_layout(fig, show_legend=False, xaxis_title=None, yaxis_title=None):
    fig.update_layout(
        paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family="Inter", color="#1A1A1A", size=13),
        margin=dict(l=10, r=10, t=50, b=10),
        title_font=dict(size=18, family="Playfair Display", color="#1A231E"),
        showlegend=show_legend, legend=dict(font=dict(color="#1A1A1A"))
    )
    fig.update_xaxes(title_text=xaxis_title, showgrid=False, zeroline=False, title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12))
    fig.update_yaxes(title_text=yaxis_title, showgrid=True, gridwidth=1, gridcolor='#D6CDB2', zeroline=False, title_font=dict(size=14, color="#1A1A1A", family="Inter"), tickfont=dict(color="#1A1A1A", size=12))
    return fig

def load_data():
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'gujarat_housing_data.csv')
    return pd.read_csv(path)

# ─── Overview ────────────────────────────────────────────────────────────────
def plot_avg_price_by_city(df):
    avg = df.groupby('city')['price'].mean().reset_index().sort_values('price', ascending=False)
    fig = px.bar(avg, x='city', y='price', color='city',
                 title='Average Property Price For Each City',
                 color_discrete_sequence=GUJ_COLORS)
    return clean_layout(fig, xaxis_title="City Name", yaxis_title="Average Property Price (₹)")

def plot_price_trend_by_age(df):
    trend = df.groupby('property_age')['price'].mean().reset_index().sort_values('property_age')
    fig = px.line(trend, x='property_age', y='price',
                  title='Property Value Trend line by Age')
    fig.update_traces(line_color='#B08E66', line_width=4)
    return clean_layout(fig, xaxis_title="Property Age (In Years)", yaxis_title="Average Selling Price (₹)")

def plot_prop_type_dist(df):
    mix = df['property_type'].value_counts().reset_index()
    fig = px.pie(mix, values='count', names='property_type', hole=0.6,
                 title='Distribution By Property Type', color_discrete_sequence=GUJ_COLORS)
    fig.update_traces(textposition='outside', textinfo='percent+label',
                      textfont=dict(color='#1A1A1A', size=13))
    return clean_layout(fig, show_legend=True)

# ─── Market Density ───────────────────────────────────────────────────────────
def plot_area_vs_price(df):
    fig = px.scatter(df, x='area_sqft', y='price', color='city', size='area_sqft',
                     title='Area vs Price Correlation',
                     color_discrete_sequence=GUJ_COLORS)
    fig.update_traces(marker=dict(line=dict(width=0)))
    return clean_layout(fig, show_legend=True)

def plot_top_expensive_areas(df):
    top10 = df.groupby('locality')['price'].mean().reset_index().sort_values('price', ascending=False).head(10)
    fig = px.bar(top10, x='price', y='locality', orientation='h',
                 title='Top 10 Most Expensive Localities',
                 color_discrete_sequence=[GUJ_COLORS[1]])
    fig.update_yaxes(autorange="reversed")
    return clean_layout(fig)

def plot_parking_analysis(df):
    park = df['parking'].value_counts().reset_index()
    fig = px.bar(park, x='parking', y='count', color='parking',
                 title='Parking Availability',
                 color_discrete_sequence=[GUJ_COLORS[0], GUJ_COLORS[4]])
    return clean_layout(fig)

# ─── Price Tiers ─────────────────────────────────────────────────────────────
def plot_tier_price_comp(df):
    tier = df.groupby('locality_tier')['price'].mean().reset_index()
    fig = px.bar(tier, x='locality_tier', y='price',
                 title='Locality Tier vs Average Price', color_discrete_sequence=[GUJ_COLORS[3]])
    return clean_layout(fig)

def plot_price_dist_histogram(df):
    fig = px.histogram(df, x='price', nbins=40,
                       title='Property Price Distribution', color_discrete_sequence=[GUJ_COLORS[0]])
    return clean_layout(fig)

def plot_city_listing_count(df):
    cnt = df['city'].value_counts().reset_index()
    fig = px.bar(cnt, x='city', y='count',
                 title='Total Listings by City', color_discrete_sequence=[GUJ_COLORS[1]])
    return clean_layout(fig)

# ─── Simple EDA Charts ───────────────────────────────────────────────────────
def plot_price_by_area_bucket(df):
    df_temp = df.copy()
    bins = [0, 1000, 2000, 3000, float('inf')]
    labels = ['Small (<1000 sq ft)', 'Medium (1000-2000)', 'Large (2000-3000)', 'Mansion (>3000)']
    df_temp['area_bucket'] = pd.cut(df_temp['area_sqft'], bins=bins, labels=labels)
    avg = df_temp.groupby('area_bucket')['price'].mean().reset_index()
    fig = px.bar(avg, x='area_bucket', y='price',
                 title='Average Price by Property Size',
                 color_discrete_sequence=[GUJ_COLORS[0]])
    return clean_layout(fig, xaxis_title="Property Size Category", yaxis_title="Average Price (₹)")

def plot_price_by_metro_distance(df):
    df_temp = df.copy()
    bins = [0, 2, 5, 10, float('inf')]
    labels = ['Walking (<2 km)', 'Short Drive (2-5 km)', 'Commute (5-10 km)', 'Far (>10 km)']
    df_temp['metro_bucket'] = pd.cut(df_temp['metro_distance'], bins=bins, labels=labels)
    avg = df_temp.groupby('metro_bucket')['price'].mean().reset_index()
    fig = px.bar(avg, x='metro_bucket', y='price',
                 title='How Metro Distance Affects Price',
                 color_discrete_sequence=[GUJ_COLORS[1]])
    return clean_layout(fig, xaxis_title="Distance to Nearest Metro", yaxis_title="Average Price (₹)")

def plot_furnishing_price(df):
    furn = df.groupby('furnishing')['price'].mean().reset_index().sort_values('price', ascending=False)
    fig = px.bar(furn, x='furnishing', y='price', color='furnishing',
                 title='Does Furnishing Increase Value?',
                 color_discrete_sequence=GUJ_COLORS)
    return clean_layout(fig, xaxis_title="Furnishing Status", yaxis_title="Average Price (₹)")

def plot_price_category_donut(df):
    def classify(p):
        if p < 5000000: return 'Affordable (<50L)'
        elif p <= 15000000: return 'Mid Range (50L-1.5Cr)'
        else: return 'Premium (>1.5Cr)'
    df_temp = df.copy()
    df_temp['price_category'] = df_temp['price'].apply(classify)
    cnt = df_temp['price_category'].value_counts().reset_index()
    fig = px.pie(cnt, values='count', names='price_category', hole=0.6,
                 title='Market Share by Price Bracket',
                 color_discrete_sequence=GUJ_COLORS)
    fig.update_traces(textposition='outside', textinfo='percent+label',
                      textfont=dict(color='#1A1A1A', size=13))
    return clean_layout(fig, show_legend=False)
