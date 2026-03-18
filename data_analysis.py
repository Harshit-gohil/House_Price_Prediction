import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Executive Theme Palette for Gujarat
GUJ_COLORS = ['#B08E66', '#1A231E', '#31572C', '#7D8D84', '#D6CDB2']

def load_data():
    return pd.read_csv('data/gujarat_housing_data.csv')

def clean_layout(fig, show_legend=False):
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", color="#1A1A1A"),
        margin=dict(l=10, r=10, t=50, b=10),
        title_font=dict(size=18, family="Playfair Display", color="#31572C"),
        showlegend=show_legend
    )
    fig.update_xaxes(showgrid=False, zeroline=False, title_font=dict(size=12))
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#EAE4D3', zeroline=False, title_font=dict(size=12))
    return fig

# --- SECTION 1: Gujarat Overview (3 Charts) ---

def plot_avg_price_by_city(df):
    avg_price = df.groupby('city')['price'].mean().reset_index().sort_values('price', ascending=False)
    fig = px.bar(avg_price, x='city', y='price',
                 title='Average Property Price (₹)',
                 color='city',
                 color_discrete_sequence=GUJ_COLORS)
    return clean_layout(fig)

def plot_psqft_comparison(df):
    df['psqft'] = df['price'] / df['area']
    avg_psqft = df.groupby('city')['psqft'].mean().reset_index().sort_values('psqft', ascending=False)
    fig = px.bar(avg_psqft, x='city', y='psqft',
                 title='Price Per Sq.Ft Comparison (₹)',
                 color_discrete_sequence=[GUJ_COLORS[0]])
    return clean_layout(fig)

def plot_prop_type_dist(df):
    mix = df['property_type'].value_counts().reset_index()
    fig = px.pie(mix, values='count', names='property_type', hole=0.6,
                 title='Property Type Distribution',
                 color_discrete_sequence=GUJ_COLORS)
    fig.update_traces(textposition='outside', textinfo='percent+label')
    return clean_layout(fig, show_legend=True)

# --- SECTION 2: Market Sprawl & Density (3 Charts) ---

def plot_area_vs_price(df):
    fig = px.scatter(df, x='area', y='price', color='city', size='area',
                     title='Area vs Price Correlation',
                     color_discrete_sequence=GUJ_COLORS)
    fig.update_traces(marker=dict(line=dict(width=0))) # clean edges
    return clean_layout(fig, show_legend=True)

def plot_top_expensive_areas(df):
    top_10 = df.groupby('locality')['price'].mean().reset_index().sort_values('price', ascending=False).head(10)
    fig = px.bar(top_10, x='price', y='locality', orientation='h',
                 title='Top 10 Expensive Localities',
                 color_discrete_sequence=[GUJ_COLORS[2]])
    fig.update_yaxes(autorange="reversed") # Highest at top
    return clean_layout(fig)

def plot_parking_analysis(df):
    park_count = df['parking'].value_counts().reset_index()
    fig = px.bar(park_count, x='parking', y='count',
                 title='Parking Availability',
                 color='parking',
                 color_discrete_sequence=[GUJ_COLORS[1], GUJ_COLORS[4]])
    return clean_layout(fig)

# --- SECTION 3: Inventory & Tiers (4 Charts as requested 7-10) ---

def plot_tier_price_comp(df):
    tier_price = df.groupby('locality_tier')['price'].mean().reset_index()
    fig = px.bar(tier_price, x='locality_tier', y='price',
                 title='Locality Tier Average Prices',
                 color_discrete_sequence=[GUJ_COLORS[3]])
    return clean_layout(fig)

def plot_price_dist_histogram(df):
    fig = px.histogram(df, x='price', nbins=30,
                       title='Price Distribution Snapshot',
                       color_discrete_sequence=[GUJ_COLORS[0]])
    return clean_layout(fig)

def plot_city_listing_count(df):
    count = df['city'].value_counts().reset_index()
    fig = px.bar(count, x='city', y='count',
                 title='City Property Listing Count',
                 color_discrete_sequence=[GUJ_COLORS[1]])
    return clean_layout(fig)
