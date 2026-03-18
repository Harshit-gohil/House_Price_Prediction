# 🦁 Gujarat Real Estate Analytics & Property Price Prediction

A **professional-grade Real Estate Analytics Platform** built with Python, Streamlit, and Machine Learning — designed for academic Data Analytics project requirements.

---

## 🌟 Features

### 📊 Dashboard (8 Pages)
| Page | Description |
|------|-------------|
| 📊 Overview | Market KPIs, average price by city, property type distribution |
| 🌍 Market Density | Area vs price scatter, top localities, parking analysis |
| 📈 Price Tiers | Tier comparison, histogram, listing counts |
| ⚖️ City Comparison | Side-by-side city box plots and stats |
| 🔬 EDA Insights | Full EDA:  univariate, bivariate, multivariate, stats summary |
| 🤖 Model Performance | R², MAE, MSE for 3 models + confusion matrix |
| 💰 AI Price Estimator | Live Random Forest prediction with ±7% confidence |
| 💬 Chatbot Assistant | Botpress AI real estate assistant |

### 🤖 Machine Learning
- Simple Linear Regression (area → price)
- Multiple Linear Regression (6 features)
- Random Forest Regressor (all features, highest accuracy)
- Logistic Regression Classifier (Affordable / Mid Range / Premium)

### 📈 Visualizations (15+ Charts)
- Bar charts, scatter plots, pie charts, histograms
- Boxplots, heatmaps, pairplots
- Confusion matrix, R² comparison, MAE comparison

### 💬 Botpress Chatbot
- Embedded AI assistant in the dashboard
- Answers questions about prices, trends, localities
- See `chatbot/botpress_setup.md` for activation steps

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Dashboard | [Streamlit](https://streamlit.io/) |
| Data | [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/) |
| Visualization | [Plotly](https://plotly.com/), [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/) |
| Machine Learning | [Scikit-Learn](https://scikit-learn.org/) |
| Model Storage | [Joblib](https://joblib.readthedocs.io/) |
| Chatbot | [Botpress](https://botpress.com/) |

---

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Dataset & Train Models
```bash
python models/train_model.py
```

### 3. Launch Dashboard
```bash
streamlit run dashboard/app.py
```

---

## 📁 Project Structure

```
House_price/
├── data/
│   └── gujarat_housing_data.csv       # Generated dataset
├── models/
│   ├── train_model.py                 # Data generation + model training
│   ├── rf_model.pkl                   # Random Forest model
│   ├── regression_model.pkl           # Multiple LR model
│   ├── classifier_model.pkl           # Logistic Regression classifier
│   ├── guj_encoders.pkl               # Label encoders
│   └── metrics.pkl                    # Saved evaluation metrics
├── dashboard/
│   ├── app.py                         # Main Streamlit application
│   ├── data_analysis.py               # Chart functions
│   └── utils.py                       # CSS + UI helpers
├── chatbot/
│   └── botpress_setup.md              # Botpress integration guide
├── notebooks/
│   └── EDA_analysis.ipynb             # Jupyter EDA notebook
├── report/
│   └── project_report.md             # Academic project report
└── requirements.txt
```

---

## 🗺️ Cities Covered

Ahmedabad · Surat · Vadodara · Rajkot · Gandhinagar · Bhavnagar · Jamnagar

## 🎨 Color Palette

| Color | Hex | Role |
|-------|-----|------|
| Deep Forest Green | `#31572C` | Primary / Headers |
| Dark BG | `#0F1A13` | Sidebar |
| Soft Beige | `#EAE4D3` | Page Background |
| Accent Tan | `#B08E66` | Highlights / Cards |

---

*© 2026 Gujarat Real Estate Analytics Platform — Developed with Python, Streamlit & Antigravity*
