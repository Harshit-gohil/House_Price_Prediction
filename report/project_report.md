# Gujarat Real Estate Analytics & Property Price Prediction
## Project Report — Academic Data Analytics Project

---

## 1. Project Overview

| Item | Detail |
|------|--------|
| **Project Title** | Gujarat Real Estate Analytics and Property Price Prediction |
| **Domain** | Real Estate Analytics — Gujarat, India |
| **Tech Stack** | Python, Streamlit, Scikit-Learn, Plotly, Matplotlib, Seaborn |
| **Dataset** | `gujarat_housing_data.csv` — 2,500 synthetic-realistic records |
| **ML Models** | Simple LR, Multiple LR, Random Forest Regressor, Logistic Regression |
| **Dashboard** | 8-page Streamlit multi-page app |
| **Chatbot** | Botpress AI Assistant (embedded Webchat widget) |

---

## 2. Problem Statement

The real estate market in Gujarat is rapidly expanding, but buyers, sellers, and investors often lack
data-driven insights to make informed decisions. This project builds a comprehensive analytics platform that:

- Analyzes market trends across 7 major Gujarat cities
- Identifies price drivers using statistical and ML methods
- Provides an AI-powered property price estimator
- Offers an intelligent chatbot for real estate queries

---

## 3. Dataset Description

### File: `data/gujarat_housing_data.csv`

**Total Records:** 2,500  
**Columns:** 12

### Quantitative Variables

| Column | Description |
|--------|-------------|
| `price` | Property price in Indian Rupees (₹) |
| `area_sqft` | Property area in square feet |
| `price_per_sqft` | Price per square foot (₹) |
| `metro_distance` | Distance to nearest metro station (km) |
| `highway_distance` | Distance to nearest highway (km) |
| `property_age` | Age of the property in years |

### Qualitative Variables

| Column | Description |
|--------|-------------|
| `city` | Gujarat city (7 options) |
| `locality` | Specific locality name |
| `property_type` | Apartment / Villa / Row House |
| `furnishing` | Furnished / Semi-Furnished / Unfurnished |
| `parking` | Yes / No |
| `locality_tier` | Prime / Mid / Developing |

---

## 4. Cities & Localities Covered

| City | Localities |
|------|-----------|
| Ahmedabad | Satellite, Prahlad Nagar, Bodakdev, Bopal, Ghatlodia |
| Surat | Vesu, Adajan, Varachha, Piplod, Katargam |
| Vadodara | Alkapuri, Gotri, Sayajigunj, Vasna, Manjalpur |
| Rajkot | Kalavad Road, Yagnik Road, Race Course, Raiya Road, Mavdi |
| Gandhinagar | Sector 11, Sector 21, Sargasan, Kudasan, Raysan |
| Bhavnagar | Kaliabid, Waghawadi Road, Vidhyanagar, Ghogha Circle, Takhteshwar |
| Jamnagar | Park Colony, Patel Colony, Summair Club Road, Indraprasth, Digvijay Plot |

---

## 5. Exploratory Data Analysis (EDA)

### Univariate Analysis
- Price distribution: Right-skewed — majority in ₹30L–₹2Cr range
- Area distribution: Majority 600–2500 sq.ft
- Price per sq.ft: Varies from ₹2,000 (Developing) to ₹8,000+ (Prime)
- Property age: New properties (0–5 years) command 15–25% premium

### Bivariate Analysis
- Area vs Price: Strong positive correlation (r ≈ 0.65)
- City vs Price: Ahmedabad highest, Bhavnagar lowest
- Tier vs Price: Prime 40–60% over Developing
- Furnishing vs Price: Furnished adds ₹8–15 Lakh

### Multivariate Analysis
- Correlation heatmap reveals `area_sqft` as the strongest predictor
- `metro_distance` has negative correlation with price
- `property_age` has mild negative correlation with price

### Statistical Summary

| Metric | Price (₹) |
|--------|-----------|
| Mean | ~₹78 Lakhs |
| Median | ~₹62 Lakhs |
| Std Dev | ~₹55 Lakhs |
| Skewness | +1.8 (right-skewed) |
| Kurtosis | ~5.2 (heavy-tailed) |

---

## 6. Machine Learning Models

### Regression Models

| Model | Features | R² Score | MAE |
|-------|----------|----------|-----|
| Simple Linear Regression | area_sqft only | ~0.42 | High |
| Multiple Linear Regression | 6 numeric features | ~0.62 | Moderate |
| Random Forest Regressor | All 10 features | ~0.92+ | Low |

### Classification Model

| Model | Target | Accuracy |
|-------|--------|----------|
| Logistic Regression | Affordable / Mid Range / Premium | ~82–88% |

### Price Categories

| Category | Price Range |
|----------|-------------|
| Affordable | Below ₹50 Lakh |
| Mid Range | ₹50 Lakh – ₹1.5 Crore |
| Premium | Above ₹1.5 Crore |

---

## 7. Dashboard Pages

| Page | Description |
|------|-------------|
| 📊 Overview | Market KPIs, avg price by city, property type distribution |
| 🌍 Market Density | Area vs price, top localities, parking analysis |
| 📈 Price Tiers | Tier comparison, price histogram, listing counts |
| ⚖️ City Comparison | Side-by-side city box plots and metrics |
| 🔬 EDA Insights | Full EDA: stats, univariate, bivariate, multivariate |
| 🤖 Model Performance | R², MAE, MSE for all models, confusion matrix |
| 💰 AI Price Estimator | Live Random Forest price prediction with confidence range |
| 💬 Chatbot Assistant | Botpress AI real estate assistant |

---

## 8. Key Findings

1. **Location dominates price**: City + Tier explain more than 60% of price variance
2. **Prime tier premium**: 40–60% over Developing tier properties
3. **Furnished premium**: Adds ₹8–15 Lakhs over unfurnished
4. **Metro proximity**: Every 1km reduction adds ₹2–4 Lakhs
5. **Property age**: Newer (<5 yr) properties fetch 15–25% premium
6. **Villas**: 1.5–2× more expensive than apartments of same area

---

## 9. Folder Structure

```
House_price/
├── data/
│   └── gujarat_housing_data.csv
├── models/
│   ├── train_model.py
│   ├── rf_model.pkl
│   ├── regression_model.pkl
│   ├── classifier_model.pkl
│   ├── guj_encoders.pkl
│   └── metrics.pkl
├── dashboard/
│   ├── app.py
│   ├── data_analysis.py
│   └── utils.py
├── chatbot/
│   └── botpress_setup.md
├── notebooks/
│   └── EDA_analysis.ipynb
├── report/
│   └── project_report.md
└── requirements.txt
```

---

## 10. How to Run

```bash
# Step 1: Install dependencies
pip install -r requirements.txt

# Step 2: Generate data and train models
python models/train_model.py

# Step 3: Launch the dashboard
streamlit run dashboard/app.py
```

---

## 11. Future Scope

- Integrate live MagicBricks / 99acres API for real data
- Add time-series forecasting for 2025–2026 price trends
- Deploy on Streamlit Cloud for public access
- Train a deep learning model (neural network) for price prediction
- Add geospatial maps using Folium or Deck.gl
- SMS/email alerts for price changes in tracked localities

---

*© 2026 — Gujarat Real Estate Analytics Platform | Developed with Python & Streamlit*
