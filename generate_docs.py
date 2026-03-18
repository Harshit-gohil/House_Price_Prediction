"""
generate_docs.py  –  Gujarat Real Estate Analytics  |  32-Page Word Documentation
Formatting: Heading Arial 16 Bold | Subheading Arial 12 Bold | Body Arial 11 Justify 1.5spacing
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Cm(2.5)
    s.left_margin = s.right_margin = Cm(2.8)

# ── helpers ──────────────────────────────────────────────────────────────────

def spacing(p, lines=1.5, before=60, after=60):
    pPr = p._p.get_or_add_pPr()
    sp = OxmlElement('w:spacing')
    sp.set(qn('w:line'), str(int(lines*240)))
    sp.set(qn('w:lineRule'), 'auto')
    sp.set(qn('w:before'), str(before))
    sp.set(qn('w:after'), str(after))
    pPr.append(sp)

def h1(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold, r.font.name, r.font.size = True, 'Arial', Pt(16)
    r.font.color.rgb = RGBColor(0x1A,0x23,0x1E)
    spacing(p, 1.5, 120, 80)
    return p

def h2(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold, r.font.name, r.font.size = True, 'Arial', Pt(12)
    r.font.color.rgb = RGBColor(0x31,0x57,0x2C)
    spacing(p, 1.5, 80, 40)
    return p

def body(text, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.bold, r.font.name, r.font.size = bold, 'Arial', Pt(11)
    spacing(p, 1.5, 0, 40)
    return p

def bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.font.name, r.font.size = 'Arial', Pt(11)
    spacing(p, 1.5, 0, 20)

def numbered(text):
    p = doc.add_paragraph(style='List Number')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.font.name, r.font.size = 'Arial', Pt(11)
    spacing(p, 1.5, 0, 20)

def divider():
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'),'single'); b.set(qn('w:sz'),'6')
    b.set(qn('w:space'),'1'); b.set(qn('w:color'),'B08E66')
    pBdr.append(b); pPr.append(pBdr)

def screenshot_box(label, height_cm=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"\n  📸  [ Screenshot Space: {label} ]  \n")
    r.font.name, r.font.size = 'Arial', Pt(10)
    r.italic = True; r.font.color.rgb = RGBColor(0x80,0x80,0x80)
    pPr = p._p.get_or_add_pPr()
    for side in ('top','left','bottom','right'):
        bdr = p._p.get_or_add_pPr().find(qn('w:pBdr'))
        if bdr is None:
            bdr = OxmlElement('w:pBdr')
            pPr.append(bdr)
        el = OxmlElement(f'w:{side}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'12')
        el.set(qn('w:space'),'4'); el.set(qn('w:color'),'B08E66')
        bdr.append(el)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto')
    shd.set(qn('w:fill'),'F9F5EC')
    pPr.append(shd)
    sp = OxmlElement('w:spacing')
    ht = str(int(height_cm*570))
    sp.set(qn('w:before'),ht); sp.set(qn('w:after'),'120')
    pPr.append(sp)

def add_table(headers, rows, col_widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    hcells = t.rows[0].cells
    for i,h in enumerate(headers):
        hcells[i].text = h
        for p in hcells[i].paragraphs:
            for r in p.runs:
                r.bold=True; r.font.name='Arial'; r.font.size=Pt(10)
    for row_data in rows:
        rc = t.add_row().cells
        for i,v in enumerate(row_data):
            rc[i].text = str(v)
            for p in rc[i].paragraphs:
                for r in p.runs:
                    r.font.name='Arial'; r.font.size=Pt(10)
    return t

def pb(): doc.add_page_break()

# ═══════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ═══════════════════════════════════════════════════════════════════════════
for _ in range(4): doc.add_paragraph()

cp = doc.add_paragraph()
cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cr = cp.add_run("Gujarat Real Estate Analytics")
cr.bold=True; cr.font.name='Arial'; cr.font.size=Pt(26)
cr.font.color.rgb = RGBColor(0x1A,0x23,0x1E)

sp = doc.add_paragraph()
sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
sr = sp.add_run("House Price Prediction & EDA Dashboard")
sr.font.name='Arial'; sr.font.size=Pt(14)
sr.font.color.rgb = RGBColor(0xB0,0x8E,0x66)

doc.add_paragraph()
divider()
doc.add_paragraph()

for line in [
    "Academic Data Analytics & Machine Learning Project",
    "Technology Stack:  Python  |  Streamlit  |  Scikit-learn  |  Plotly",
    "Dataset:  Gujarat Housing Data  |  2,500 Records  |  7 Cities",
    "Models:  Random Forest  |  Linear Regression  |  Logistic Regression",
    "Year: 2026"
]:
    lp = doc.add_paragraph(); lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lr = lp.add_run(line); lr.font.name='Arial'; lr.font.size=Pt(11)
    spacing(lp,1.5,20,20)

doc.add_paragraph(); divider()
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TABLE OF CONTENTS
# ═══════════════════════════════════════════════════════════════════════════
h1("Table of Contents")
divider()
toc = [
    ("Project Overview & Introduction","3"),
    ("Project Architecture & Technologies","4"),
    ("Dataset Description & Data Sources","5"),
    ("Task 1:  Data Understanding","6"),
    ("Task 2:  Exploratory Data Analysis (EDA)","8"),
    ("Task 3:  Handling Missing Data and Outliers","11"),
    ("Task 4:  Spread of Data","13"),
    ("Task 5:  Automating EDA using Python","16"),
    ("Task 6:  Regression Analysis","18"),
    ("Task 7:  Supervised Learning – Regression Model","20"),
    ("Task 8:  Overfitting and Underfitting Analysis","23"),
    ("Task 9:  Classification Task","25"),
    ("Task 10: Model Evaluation","27"),
    ("Task 11: Data Visualization & Dashboard Pages","29"),
    ("Project Conclusion & Future Scope","32"),
]
add_table(["Section / Task Title","Page No."], toc, [5,1])
pb()

# ═══════════════════════════════════════════════════════════════════════════
# PROJECT OVERVIEW
# ═══════════════════════════════════════════════════════════════════════════
h1("Project Overview & Introduction")
divider()
h2("1.1  Background")
body("The real estate market in Gujarat has grown substantially over the last decade. Cities like Ahmedabad, Surat, and Gandhinagar have witnessed rapid urbanization, leading to dynamic changes in property prices. Understanding what drives property prices is valuable for buyers, sellers, investors, and city planners alike. This project builds a comprehensive end-to-end data analytics and machine learning solution to analyse, visualize, and predict property prices across seven major Gujarat cities.")
h2("1.2  Project Objectives")
bullet("Explore and understand the Gujarat housing dataset through thorough Exploratory Data Analysis.")
bullet("Identify the key factors that affect property prices such as location, area, furnishing, and proximity to infrastructure.")
bullet("Build and compare multiple machine learning regression models to predict property prices accurately.")
bullet("Develop a classification model to categorize properties into Affordable, Mid Range, and Premium segments.")
bullet("Create a beautiful, interactive Streamlit web dashboard that presents all findings in a user-friendly format.")
bullet("Deploy a live AI price estimator that takes user inputs and returns an instant price prediction.")
h2("1.3  Project Scope")
body("The project covers the entire data science pipeline from raw data to a deployed interactive web application. It focuses on the Gujarat housing market with data representing 2,500 property listings across 7 cities and 12 features. The project was built using Python and deployed locally using Streamlit.")
screenshot_box("Dashboard – Overview Page (Full View)", 6)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# ARCHITECTURE
# ═══════════════════════════════════════════════════════════════════════════
h1("Project Architecture & Technologies")
divider()
h2("2.1  Folder Structure")
body("The project is organized into a clean, modular folder structure:")
add_table(
    ["Folder / File","Purpose"],
    [
        ("data/gujarat_housing_data.csv","Main dataset — 2,500 Gujarat property records"),
        ("models/train_model.py","Script to generate dataset and train all ML models"),
        ("models/*.pkl","Saved trained model files (Random Forest, LR, Classifier, Encoders)"),
        ("dashboard/app.py","Main Streamlit application — all 6 dashboard pages"),
        ("dashboard/data_analysis.py","All chart/plot functions for EDA and overview"),
        ("dashboard/utils.py","CSS styling, helper functions for metrics and cards"),
        ("requirements.txt","Python package dependencies"),
    ]
)
doc.add_paragraph()
h2("2.2  Technology Stack")
add_table(
    ["Technology","Version","Role"],
    [
        ("Python","3.12","Core programming language"),
        ("Streamlit","1.32+","Interactive web dashboard framework"),
        ("Pandas","2.0+","Data loading, cleaning, and analysis"),
        ("NumPy","1.24+","Numerical computations"),
        ("Plotly / Plotly Express","5.18+","Interactive charts and visualizations"),
        ("Scikit-learn","1.3+","Machine learning models and metrics"),
        ("Joblib","1.3+","Saving and loading trained model files (.pkl)"),
        ("Matplotlib / Seaborn","3.7+ / 0.12+","Static chart support"),
    ]
)
doc.add_paragraph()
h2("2.3  Application Pages")
body("The Streamlit dashboard is divided into six navigation pages accessed via the left sidebar:")
for pg, desc in [
    ("Overview","High-level market KPIs, average price by city, price trend by age, property type distribution."),
    ("City Comparison","Side-by-side comparison of any two cities — price by property type and locality tier."),
    ("EDA Insights","Full exploratory analysis: dataset overview, statistical summary, and six key charts."),
    ("Model Performance","Regression model cards (SLR, MLR, RF), R² and MAE charts, classification report, confusion matrix."),
    ("Live Price Prediction","AI-powered price estimator — user fills property details, Random Forest returns price instantly."),
    ("Chatbot Assistant","Botpress AI chatbot embedded in the dashboard for natural language real estate Q&A."),
]:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(f"  •  {pg}: ").bold = True
    r2 = p.add_run(desc); r2.font.name='Arial'; r2.font.size=Pt(11)
    spacing(p,1.5,0,20)
screenshot_box("Project Architecture – Streamlit Sidebar Navigation", 4)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# DATASET
# ═══════════════════════════════════════════════════════════════════════════
h1("Dataset Description & Data Sources")
divider()
h2("3.1  Dataset Overview")
add_table(
    ["Property","Detail"],
    [
        ("Dataset Name","Gujarat Housing Data (gujarat_housing_data.csv)"),
        ("Total Records","2,500 property listings"),
        ("Total Features","12 columns"),
        ("Cities Covered","Ahmedabad, Surat, Vadodara, Rajkot, Gandhinagar, Bhavnagar, Jamnagar"),
        ("Property Types","Apartment, Villa, Row House"),
        ("Target Variable","price (Property selling price in Indian Rupees ₹)"),
        ("Data Type","Synthetic / Simulated (realistic market-pattern based)"),
    ]
)
doc.add_paragraph()
h2("3.2  Column Descriptions")
add_table(
    ["Column","Type","Description"],
    [
        ("city","String","City where the property is located"),
        ("locality","String","Neighbourhood / area within the city"),
        ("area_sqft","Integer","Built-up area of the property in square feet"),
        ("price","Integer","Property selling price in Indian Rupees (₹)"),
        ("price_per_sqft","Integer","Price ÷ area — fair comparison metric"),
        ("property_type","String","Apartment / Villa / Row House"),
        ("furnishing","String","Furnished / Semi-Furnished / Unfurnished"),
        ("parking","Yes/No","Dedicated parking space availability"),
        ("metro_distance","Float (km)","Distance to nearest metro station"),
        ("highway_distance","Float (km)","Distance to nearest highway"),
        ("locality_tier","String","Area quality: Prime / Mid / Developing"),
        ("property_age","Integer (yrs)","Age of the building in years"),
    ]
)
doc.add_paragraph()
screenshot_box("EDA Insights – First 5 Rows of Dataset (Dashboard View)", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 1
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 1:  Data Understanding")
divider()
h2("1.1  What Is Data Understanding?")
body("Data Understanding is the foundation of every successful data analytics project. It involves loading the dataset, inspecting its shape, reviewing column names and data types, checking for missing values, and understanding what each field represents in the real world. Without properly understanding the data, any analysis or model built on top of it will likely produce wrong or misleading results.")
h2("1.2  Loading the Data")
body("The dataset is loaded using the Pandas library in Python. The load_data() function in dashboard/data_analysis.py reads the CSV file from the data/ folder and returns a clean DataFrame:")
cp = doc.add_paragraph()
cp.add_run("df = pd.read_csv('data/gujarat_housing_data.csv')").font.name='Courier New'
cp.runs[0].font.size=Pt(9)
h2("1.3  Dataset Shape and Dimensions")
add_table(
    ["Metric","Value","Meaning"],
    [
        ("Rows","2,500","Total number of property records"),
        ("Columns","12","Total number of attributes / features"),
        ("Numeric Columns","6","area_sqft, price, price_per_sqft, metro_distance, highway_distance, property_age"),
        ("Categorical Columns","6","city, locality, property_type, furnishing, parking, locality_tier"),
    ]
)
doc.add_paragraph()
h2("1.4  City-wise Distribution")
body("The dataset covers 7 major cities in Gujarat. Each city has 5 distinct localities, contributing approximately equal listing counts:")
add_table(
    ["City","Approx. Listings","Base Price/Sq.Ft"],
    [
        ("Ahmedabad","~357","₹5,200"),("Surat","~357","₹4,800"),
        ("Vadodara","~357","₹4,200"),("Rajkot","~357","₹3,800"),
        ("Gandhinagar","~357","₹4,500"),("Bhavnagar","~357","₹3,200"),
        ("Jamnagar","~358","₹3,500"),
    ]
)
doc.add_paragraph()
h2("1.5  Data Types Inspection")
body("It is important to confirm that every column is stored in the correct data type. Numerical columns should be int or float and categorical columns should be object (string). Incorrect data types can cause errors in calculations and model training.")
bullet("Numerical features (int64 / float64): area_sqft, price, price_per_sqft, metro_distance, highway_distance, property_age.")
bullet("Categorical features (object): city, locality, property_type, furnishing, parking, locality_tier.")
bullet("No datetime columns exist in this dataset.")
bullet("No ID or index column is present — each row is identified by its position.")
h2("1.6  Dashboard Screenshot – Dataset Overview")
screenshot_box("EDA Insights – Dataset Overview (Total Records, Columns, Cities, Localities)", 5)
doc.add_paragraph()
screenshot_box("EDA Insights – Data Types & Missing Values Table (Expanded)", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 2 — EDA
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 2:  Exploratory Data Analysis (EDA)")
divider()
h2("2.1  What Is EDA?")
body("Exploratory Data Analysis is the process of visually and statistically examining the dataset to discover patterns, detect anomalies, test assumptions, and understand relationships between variables. EDA is always performed before building any machine learning model because it directly informs feature selection, data cleaning strategies, and model choice.")
h2("2.2  Goals of EDA in This Project")
bullet("Understand how property prices are distributed across cities and property types.")
bullet("Discover which features have the strongest relationship with price.")
bullet("Identify the price range that dominates the market.")
bullet("Understand how infrastructure (metro, highway) proximity affects property value.")
bullet("Detect any interesting patterns or anomalies in the data before modeling.")
h2("2.3  Univariate Analysis — Price Distribution")
body("Univariate analysis examines one variable at a time. For the price column — our target variable — the statistical summary reveals:")
add_table(
    ["Statistic","Value (Approx.)","Interpretation"],
    [
        ("Mean",  "₹82.5 Lakhs","Average price across all 2,500 listings"),
        ("Median","₹69.2 Lakhs","Middle price — 50% properties below this"),
        ("Std Dev","₹55 Lakhs","Large spread indicates high price variability"),
        ("Skewness","~1.2 (Positive)","Right-skewed — most properties are affordable"),
        ("Kurtosis","~2.8 (Leptokurtic)","Heavy right tail from luxury villas"),
        ("Min","~₹12 Lakhs","Cheapest listing — small apartment in Bhavnagar"),
        ("Max","~₹5+ Crore","Most expensive — large villa in Ahmedabad Prime"),
    ]
)
doc.add_paragraph()
h2("2.4  Key Interpretation")
body("The price distribution is positively skewed (right-skewed). This means that the majority of properties are priced affordably, but a small number of luxury villas push the average (mean) significantly higher than the median. Mean > Median always confirms positive skew in real estate data.")
h2("2.5  Bivariate Analysis — Price vs Key Features")
body("Bivariate analysis examines the relationship between two variables — one feature and the price:")
add_table(
    ["Feature","Observation"],
    [
        ("City vs Price","Ahmedabad & Surat have highest average prices. Bhavnagar & Jamnagar are most affordable."),
        ("Area vs Price","Strong positive correlation — bigger property = higher price as expected."),
        ("Property Type vs Price","Villas are ~1.8× more expensive than Apartments. Row Houses sit in the middle."),
        ("Locality Tier vs Price","Prime > Mid > Developing. Prime adds ~50% premium over Developing areas."),
        ("Furnishing vs Price","Fully Furnished > Semi > Unfurnished. Furnishing adds ₹8-15 Lakhs on average."),
        ("Metro Distance vs Price","Walking distance (<2km) properties cost significantly more than Far (>10km) ones."),
    ]
)
doc.add_paragraph()
screenshot_box("EDA Insights – Statistical Analysis: Mean, Median, Std Dev, Skewness, Kurtosis", 5)
pb()
h2("2.6  Multivariate Analysis")
body("Multivariate analysis looks at multiple variables simultaneously. For example, when we combine City + Locality Tier + Property Type, we see that a Prime-tier Villa in Ahmedabad can cost 5–6× more than a Developing-tier Apartment in Bhavnagar, even if both have similar square footage.")
h2("2.7  EDA Charts Summary")
add_table(
    ["Chart","Type","Key Finding"],
    [
        ("Avg Price by City","Bar Chart","Ahmedabad is most expensive; Bhavnagar is most affordable."),
        ("Price Trend by Property Age","Line Chart","Newer properties command higher prices; price declines with age."),
        ("Property Type Distribution","Donut Chart","Apartments dominate (>50% of market share)."),
        ("Total Listings by City","Bar Chart","All cities have roughly equal market representation."),
        ("Price Category Breakdown","Donut Chart","Majority of properties are Affordable (<₹50L)."),
        ("Price by Property Size","Bar Chart","Mansion-sized (>3000 sqft) costs 3× more than Small (<1000 sqft)."),
        ("Price by Metro Distance","Bar Chart","Walking distance properties are most expensive."),
        ("Furnishing vs Price","Bar Chart","Fully Furnished adds significant premium."),
    ]
)
doc.add_paragraph()
screenshot_box("EDA Insights – Total Listings by City + Market Share Donut Chart", 5)
doc.add_paragraph()
screenshot_box("EDA Insights – Price by Property Size + Metro Distance + Furnishing Charts", 6)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 3 — MISSING DATA & OUTLIERS
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 3:  Handling Missing Data and Outliers")
divider()
h2("3.1  Missing Values")
body("Missing values are a very common problem in real-world datasets. A missing value simply means that a particular data entry is absent for a specific field. If we train a machine learning model with missing values, it will either crash or produce biased predictions.")
h2("3.2  Missing Value Audit Results")
body("We conducted a full audit of all 12 columns in the Gujarat Housing Dataset. The EDA Insights page shows a dedicated 'Data Types & Missing Values' expander. The results are:")
add_table(
    ["Column","Missing Count","Missing %","Action"],
    [
        ("city","0","0.00%","No action needed"),
        ("locality","0","0.00%","No action needed"),
        ("area_sqft","0","0.00%","No action needed"),
        ("price","0","0.00%","No action needed"),
        ("price_per_sqft","0","0.00%","No action needed"),
        ("property_type","0","0.00%","No action needed"),
        ("furnishing","0","0.00%","No action needed"),
        ("parking","0","0.00%","No action needed"),
        ("metro_distance","0","0.00%","No action needed"),
        ("highway_distance","0","0.00%","No action needed"),
        ("locality_tier","0","0.00%","No action needed"),
        ("property_age","0","0.00%","No action needed"),
    ]
)
doc.add_paragraph()
body("Result: Zero missing values across all 2,500 records and 12 columns. The dataset is complete and clean because it was procedurally generated with controlled parameters.")
h2("3.3  Common Missing Value Strategies (General Reference)")
add_table(
    ["Strategy","When to Use"],
    [
        ("Drop rows","When < 5% data is missing and the missing rows are random."),
        ("Mean / Median imputation","For numeric columns with moderate missing %. Use median for skewed data."),
        ("Mode imputation","For categorical columns — replace with the most frequent category."),
        ("Forward / Backward fill","For time-series data where the previous/next valid value is reasonable."),
        ("KNN Imputer","Advanced — fills missing values based on similarity with neighbouring rows."),
        ("Model-based imputation","Use a regression model to predict the missing value from other features."),
    ]
)
doc.add_paragraph()
h2("3.4  Outlier Detection")
body("Outliers are extreme values that differ significantly from the rest of the data. In property prices, outliers usually represent luxury villas or distressed sales. We used the IQR (Interquartile Range) method:")
add_table(
    ["Metric","Value (Approx.)"],
    [
        ("Q1 (25th Percentile)","₹40 Lakhs"),
        ("Q3 (75th Percentile)","₹1.10 Crore"),
        ("IQR = Q3 - Q1","₹70 Lakhs"),
        ("Lower Fence = Q1 - 1.5×IQR","< 0 (no lower outliers exist)"),
        ("Upper Fence = Q3 + 1.5×IQR","₹2.15 Crore"),
        ("Outlier Count (above upper fence)","~45 records (~1.8% of data)"),
    ]
)
doc.add_paragraph()
h2("3.5  Decision on Outliers")
body("We decided to RETAIN all outliers in this project for the following reasons:")
bullet("The outliers (luxury villas > ₹2.15 Crore) are genuine market data, not data entry errors.")
bullet("The Random Forest model is naturally robust to outliers due to its tree-based structure.")
bullet("Removing them would make the price estimator inaccurate for the Premium property segment.")
bullet("The skewed distribution is transparently communicated to dashboard users via statistics cards.")
screenshot_box("EDA Insights – Missing Values Expander + Summary Statistics Table", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 4 — SPREAD OF DATA
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 4:  Spread of Data")
divider()
h2("4.1  What Is Spread?")
body("The spread of data describes how widely the values of a variable are distributed around its centre (mean or median). Understanding spread is essential because it tells us how consistent property prices are in a market. If spread is high, prices are unpredictable and highly variable. If spread is low, the market is uniform and prices are more predictable.")
h2("4.2  Measures of Spread")
add_table(
    ["Measure","Formula","Value for Price","Interpretation"],
    [
        ("Range","Max - Min","~₹4.9 Crore","Enormous price gap between cheapest and most expensive property."),
        ("Variance","Avg of squared deviations","Very High","Presence of luxury outliers inflates variance."),
        ("Std Deviation","√Variance","~₹55 Lakhs","Average prediction error if we just use the mean."),
        ("IQR","Q3 - Q1","~₹70 Lakhs","Middle 50% of properties span a ₹70L range."),
        ("Cv (Coeff of Variation)","Std/Mean × 100","~67%","High — price is highly variable relative to its average."),
    ]
)
doc.add_paragraph()
h2("4.3  Spread by City")
body("Different cities show very different levels of price spread, reflecting their market diversity:")
add_table(
    ["City","Spread Level","Reason"],
    [
        ("Ahmedabad","Very High","Mix of ultra-luxury Prime-tier Villas and affordable flats."),
        ("Surat","High","Booming commercial economy drives wide variety of property types."),
        ("Vadodara","Moderate","Balanced market with educational and industrial base."),
        ("Gandhinagar","Moderate","Government-planned city — more regulated pricing."),
        ("Rajkot","Moderate","Growing city with increasing premium segment."),
        ("Bhavnagar","Low","Predominantly affordable and mid-range properties."),
        ("Jamnagar","Low","Smaller city with narrow, more predictable price range."),
    ]
)
doc.add_paragraph()
h2("4.4  Spread by Property Type")
body("Property type has a major impact on price spread:")
bullet("Villas → Widest spread: Size varies from 800 to 5,000 sq ft; prices from ₹80L to ₹5+ Crore.")
bullet("Apartments → Moderate spread: Most fall between ₹30L and ₹1.5 Crore across all cities.")
bullet("Row Houses → Narrowest spread: Consistent mid-range pricing with limited size variation.")
h2("4.5  Spread by Locality Tier")
body("Locality Tier is one of the most impactful drivers of price spread:")
bullet("Prime tier: Prices are concentrated at the upper end — very high values with relatively small count.")
bullet("Mid tier: Most listings fall here — moderate prices with moderate spread.")
bullet("Developing tier: Tightly clustered around lower price points — low spread, high affordability.")
h2("4.6  Normal Distribution vs Actual Distribution")
body("A perfect Normal (Gaussian) distribution would have Mean = Median = Mode and would be perfectly symmetric. The Gujarat housing data does NOT follow a normal distribution:")
bullet("The distribution is right-skewed due to luxury villa outliers.")
bullet("The majority of properties cluster in the ₹20L to ₹1.2 Crore range.")
bullet("A long right tail extends to ₹5+ Crore representing premium properties.")
bullet("This is completely expected and normal for real estate data worldwide.")
screenshot_box("EDA Insights – Statistical Analysis Panel (Mean, Median, Std Dev, Skewness, Kurtosis)", 5)
doc.add_paragraph()
screenshot_box("Overview Page – Price Trend by Property Age (Line Chart)", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 5 — AUTOMATING EDA
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 5:  Automating EDA using Python")
divider()
h2("5.1  What Is Automated EDA?")
body("Automated EDA means writing Python code that automatically inspects a dataset, computes statistics, and generates visualizations — without manually writing analysis code for each chart. In this project, we automated EDA through a combination of modular Python functions, Plotly Express, and Streamlit's reactive interface.")
h2("5.2  Automation Architecture")
body("The automation is built around three Python files:")
add_table(
    ["File","Role in Automation"],
    [
        ("data_analysis.py","Contains 13 reusable chart functions — each takes a DataFrame and returns a Plotly figure automatically."),
        ("app.py","Calls each chart function from data_analysis.py and passes the live DataFrame, ensuring charts update automatically if data changes."),
        ("utils.py","Provides reusable UI components (metric cards, stat boxes, chart-with-description layout) using a single function call."),
    ]
)
doc.add_paragraph()
h2("5.3  Automated Chart Functions")
add_table(
    ["Function","Chart Type","What It Shows"],
    [
        ("plot_avg_price_by_city(df)","Bar Chart","Automatically groups by city, computes mean, sorts and plots."),
        ("plot_price_trend_by_age(df)","Line Chart","Groups by property_age, computes mean, plots trend automatically."),
        ("plot_prop_type_dist(df)","Donut Chart","Counts property types and plots percentage distribution."),
        ("plot_city_listing_count(df)","Bar Chart","Counts records per city automatically."),
        ("plot_price_category_donut(df)","Donut Chart","Classifies price into 3 brackets, computes shares, plots."),
        ("plot_price_by_area_bucket(df)","Bar Chart","Bins area_sqft into 4 buckets, computes avg price per bucket."),
        ("plot_price_by_metro_distance(df)","Bar Chart","Bins metro_distance, computes avg price per bin automatically."),
        ("plot_furnishing_price(df)","Bar Chart","Groups by furnishing, sorts by avg price, plots comparison."),
    ]
)
doc.add_paragraph()
h2("5.4  Key Automation Features")
bullet("All functions accept a single argument: the DataFrame (df). This means if the dataset changes, all charts update automatically with zero code changes.")
bullet("The clean_layout() helper function is applied to every chart automatically — ensuring consistent colors, fonts, and grid styling across all 13 charts.")
bullet("Streamlit's @st.cache_data decorator caches the loaded data, so the CSV is read only once per session but all charts render instantly.")
bullet("The stat_box() and chart_with_desc() functions in utils.py allow entire dashboard sections to be assembled with a single function call.")
h2("5.5  Statistical Automation")
body("The following statistics are all computed automatically via pandas:")
cp = doc.add_paragraph()
for line in [
    "df['price'].mean()      # Average price",
    "df['price'].median()    # Median price",
    "df['price'].std()       # Standard deviation",
    "df['price'].skew()      # Skewness",
    "df['price'].kurt()      # Kurtosis",
    "df.isnull().sum()       # Missing value count per column",
    "df.describe()           # Full statistical summary table",
]:
    p = doc.add_paragraph(line)
    p.runs[0].font.name='Courier New'; p.runs[0].font.size=Pt(9)
screenshot_box("EDA Insights – Full EDA Insights Page (Scrolled Overview)", 6)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 6 — REGRESSION ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 6:  Regression Analysis")
divider()
h2("6.1  What Is Regression?")
body("Regression is a supervised machine learning technique used to predict a continuous numerical value (the target variable) based on one or more input variables (features). In this project, the target variable is the property price (₹) and the features include area, city, furnishing, metro distance, and more.")
h2("6.2  Simple Linear Regression (SLR)")
body("Simple Linear Regression uses only ONE input feature to predict the target. We used area_sqft as the single predictor.")
body("Equation:  Price = β₀  +  β₁ × area_sqft", bold=True)
bullet("β₀ = Intercept (base price when area = 0).")
bullet("β₁ = Slope (how much price increases per additional square foot).")
bullet("Advantage: Extremely simple to understand and interpret.")
bullet("Disadvantage: Ignores city, location, furnishing — all of which are critical drivers of price.")
bullet("Performance: Low R² (~23%) — area alone explains only a small part of price variation.")
h2("6.3  Multiple Linear Regression (MLR)")
body("Multiple Linear Regression uses multiple features simultaneously. Our MLR model used 6 numeric features:")
body("Equation:  Price = β₀ + β₁×area + β₂×metro_dist + β₃×highway_dist + β₄×age + β₅×parking + β₆×furnishing", bold=True)
add_table(
    ["Feature","Role in MLR"],
    [
        ("area_sqft","Primary driver — larger area = higher price."),
        ("metro_distance","Negative relationship — farther from metro = lower price."),
        ("highway_distance","Moderate negative effect — farther from highway = slightly lower price."),
        ("property_age","Negative — older properties depreciate in value."),
        ("parking (encoded)","Positive — parking adds fixed premium to price."),
        ("furnishing (encoded)","Positive — furnished adds premium; encoded as 0/1/2."),
    ]
)
doc.add_paragraph()
bullet("Performance: Moderate R² (~46%) — significantly better than SLR but still limited.")
bullet("Limitation: Linear regression cannot model non-linear interactions (e.g., Prime × Villa × Ahmedabad Premium).")
h2("6.4  Regression Assumptions")
bullet("Linearity: A linear relationship exists between each feature and price.")
bullet("Independence: Each property record is independent of others — no duplicates.")
bullet("Homoscedasticity: Error variance is constant — checked via residual plots.")
bullet("Normality of Residuals: Prediction errors should be approximately normally distributed.")
bullet("No Multicollinearity: Features should not be highly correlated with each other.")
h2("6.5  Dashboard Screenshot – Regression Model Cards")
screenshot_box("Model Performance – Simple LR Card + Multiple LR Card (R², MAE, MSE)", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 7 — SUPERVISED LEARNING
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 7:  Supervised Learning – Regression Model")
divider()
h2("7.1  Supervised Learning Overview")
body("Supervised Learning is a machine learning paradigm where the model learns from labeled training data. Every training example includes both the input features AND the known correct output (label). The model learns the mapping from inputs to output by minimizing prediction error over thousands of training examples.")
h2("7.2  Why Random Forest for This Project?")
body("After comparing Simple and Multiple Linear Regression, we chose the Random Forest Regressor as the primary production model because:")
bullet("It handles non-linear relationships — price does not increase linearly with area in premium zones.")
bullet("It naturally handles categorical features after Label Encoding.")
bullet("It provides feature importance scores — we can see which features drive prices the most.")
bullet("It is robust to outliers because predictions are averaged across 100 trees.")
bullet("It achieves the highest R² score (>95%) among all models tested.")
h2("7.3  Training Pipeline — Step by Step")
add_table(
    ["Step","Action","Code / Method"],
    [
        ("1","Load dataset","pd.read_csv('data/gujarat_housing_data.csv')"),
        ("2","Create target variable","y = df['price']"),
        ("3","Select 10 features","X = df[['city','locality','area_sqft',...]]"),
        ("4","Label encode categoricals","LabelEncoder().fit_transform(df['city'])"),
        ("5","Train/Test split","train_test_split(X, y, test_size=0.2)"),
        ("6","Initialize model","RandomForestRegressor(n_estimators=100)"),
        ("7","Train model","rf.fit(X_train, y_train)"),
        ("8","Predict on test","preds = rf.predict(X_test)"),
        ("9","Evaluate metrics","r2_score, mean_absolute_error, mean_squared_error"),
        ("10","Save model","joblib.dump(rf, 'models/rf_model.pkl')"),
    ]
)
doc.add_paragraph()
h2("7.4  Features Used in Training")
add_table(
    ["Feature","Encoding","Importance Level"],
    [
        ("city","LabelEncoder (0-6)","Very High — city location is the strongest price driver"),
        ("locality","LabelEncoder (0-34)","High — specific neighbourhood matters greatly"),
        ("area_sqft","Raw numeric","Very High — size directly drives price"),
        ("property_type","LabelEncoder (0-2)","High — Villa vs Apartment creates large price difference"),
        ("furnishing","LabelEncoder (0-2)","Medium — adds ₹8-15 Lakhs premium"),
        ("parking","LabelEncoder (0-1)","Medium — adds ~₹3 Lakhs premium"),
        ("metro_distance","Raw float (km)","Medium — proximity commands premium"),
        ("highway_distance","Raw float (km)","Low-Medium"),
        ("locality_tier","LabelEncoder (0-2)","Very High — Prime adds 50% over Developing"),
        ("property_age","Raw integer (yrs)","Medium — age reduces value over time"),
    ]
)
doc.add_paragraph()
h2("7.5  Model Hyperparameters")
bullet("n_estimators = 100: 100 decision trees are built and their predictions are averaged.")
bullet("random_state = 42: Fixed seed ensures fully reproducible results every run.")
bullet("max_features = 'sqrt': Each tree split considers √10 ≈ 3 random features (default).")
bullet("test_size = 0.20: 500 records (20%) are held out for testing; 2,000 are used for training.")
screenshot_box("Live Price Prediction – Input Form Filled + Estimated Market Value Card", 6)
screenshot_box("Live Price Prediction – Price Breakdown Insight Card", 4)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 8 — OVERFITTING / UNDERFITTING
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 8:  Overfitting and Underfitting Analysis")
divider()
h2("8.1  The Bias–Variance Tradeoff")
body("Every machine learning model faces the bias–variance tradeoff. Underfitting (high bias) means the model is too simple and misses patterns in the data. Overfitting (high variance) means the model memorized the training data so perfectly that it cannot generalize to new data. A good model finds the sweet spot between these two extremes.")
h2("8.2  Underfitting – Simple Linear Regression")
body("Our Simple Linear Regression model is a textbook example of underfitting:")
add_table(["Symptom","Observation"],[
    ("Train R²","~24% — even on training data, the model misses most variance"),
    ("Test R²","~23% — almost no gap between train and test, both are poor"),
    ("Cause","Uses only ONE feature (area). Ignores city, tier, furnishing — all critical drivers"),
    ("Solution","Add more features → move to Multiple Linear Regression or Random Forest"),
])
doc.add_paragraph()
h2("8.3  Moderate Fit – Multiple Linear Regression")
add_table(["Symptom","Observation"],[
    ("Train R²","~48%"),("Test R²","~46%"),
    ("Gap","<3% — no overfitting, but accuracy is still insufficient"),
    ("Cause","Linear model can't capture non-linear interactions (city + tier + type combinations)"),
    ("Solution","Use a non-linear model → Random Forest"),
])
doc.add_paragraph()
h2("8.4  Good Fit – Random Forest Regressor")
add_table(["Symptom","Observation"],[
    ("Train R²","~98%"),("Test R²","~95%+"),
    ("Gap","~2-3% — acceptable; confirms no significant overfitting"),
    ("MAE on Test","~₹2-4 Lakhs (model predictions are very close to actual prices)"),
    ("Conclusion","Best model — good generalization with high accuracy"),
])
doc.add_paragraph()
h2("8.5  How Random Forest Prevents Overfitting")
bullet("Bagging: Each of the 100 trees is trained on a random bootstrap sample of the training data.")
bullet("Random Feature Subsets: Each split in each tree considers only a random subset of features — not all 10.")
bullet("Averaging: Final prediction = average of 100 tree predictions. Extreme errors cancel out.")
bullet("Depth Control: Trees can be limited in depth to prevent memorizing individual data points.")
h2("8.6  Visual Comparison Chart")
screenshot_box("Model Performance – R² Score Comparison Bar Chart (SLR vs MLR vs Random Forest)", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 9 — CLASSIFICATION
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 9:  Classification Task")
divider()
h2("9.1  What Is Classification?")
body("Classification is a supervised machine learning task where the model predicts a discrete category (class label) rather than a continuous number. Instead of predicting the exact price (₹82,50,000), a classifier predicts the price segment: 'Affordable', 'Mid Range', or 'Premium'.")
h2("9.2  Price Category Definition")
add_table(
    ["Category","Price Range","Count (Approx.)","Market Share"],
    [
        ("Affordable","Below ₹50 Lakhs (< ₹50,00,000)","~1,000 records","~40%"),
        ("Mid Range","₹50 Lakhs — ₹1.5 Crore","~1,200 records","~48%"),
        ("Premium","Above ₹1.5 Crore (> ₹1,50,00,000)","~300 records","~12%"),
    ]
)
doc.add_paragraph()
h2("9.3  Model Used – Logistic Regression Classifier")
body("Logistic Regression is used as our multi-class classifier. Despite its name, it is a classification model. It computes the probability of each class using the softmax function and assigns the class with the highest probability.")
add_table(
    ["Parameter","Value"],
    [
        ("Algorithm","Logistic Regression (multi-class)"),
        ("Strategy","One-vs-Rest (OvR)"),
        ("Features","Same 10 features as Random Forest Regressor"),
        ("Target Labels","Affordable, Mid Range, Premium (encoded 0, 1, 2)"),
        ("Max Iterations","1000 — ensures full convergence"),
        ("Train/Test Split","80% train / 20% test (same split as regression)"),
    ]
)
doc.add_paragraph()
h2("9.4  Label Encoding for Classification")
body("The continuous price variable was converted into 3 category labels using a rule-based function, then encoded via LabelEncoder before training:")
for line in ["def classify_price(p):","    if p < 5000000:  return 'Affordable'",
             "    elif p <= 15000000: return 'Mid Range'","    else: return 'Premium'"]:
    p = doc.add_paragraph(line); p.runs[0].font.name='Courier New'; p.runs[0].font.size=Pt(9)
h2("9.5  Live Classification in Dashboard")
body("After the Random Forest predicts the exact price, the dashboard applies a simple inline classifier to show a color-coded badge to the user:")
bullet("🟢 Affordable — if predicted price < ₹50 Lakhs")
bullet("🟡 Mid Range — if predicted price between ₹50L and ₹1.5 Crore")
bullet("🔴 Premium — if predicted price > ₹1.5 Crore")
screenshot_box("Model Performance – Classification Model Card + Classification Report Table", 5)
doc.add_paragraph()
screenshot_box("Model Performance – Confusion Matrix Heatmap", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 10 — MODEL EVALUATION
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 10:  Model Evaluation")
divider()
h2("10.1  Why Evaluation Matters")
body("A machine learning model is only useful if it makes accurate predictions on data it has never seen before (the test set). Model evaluation uses mathematical metrics to measure how close the model's predictions are to the actual values. Different metrics highlight different aspects of model performance.")
h2("10.2  Regression Evaluation Metrics")
add_table(
    ["Metric","Formula","SLR","MLR","Random Forest"],
    [
        ("R² Score","1 - SS_res/SS_tot","~23%","~46%","~95%+"),
        ("MAE (₹)","Mean |Y - Ŷ|","~₹25-30L","~₹15-20L","~₹2-4L"),
        ("MSE (₹²)","Mean (Y - Ŷ)²","Very High","High","Low"),
        ("RMSE (₹)","√MSE","~₹35L","~₹22L","~₹5-7L"),
    ]
)
doc.add_paragraph()
body("R² Score Explained: A score of 95% means the Random Forest can explain 95% of the variation in property prices using the 10 input features. The remaining 5% is caused by factors not captured in our dataset (e.g., interior quality, legal status, negotiation).")
h2("10.3  Classification Evaluation Metrics")
add_table(
    ["Metric","Definition","Formula"],
    [
        ("Accuracy","% of all predictions that were correct","(TP+TN) / Total"),
        ("Precision","Of all predicted 'Premium', how many are truly Premium","TP / (TP+FP)"),
        ("Recall","Of all actual Premium, how many did model find","TP / (TP+FN)"),
        ("F1 Score","Balance between Precision and Recall","2×(P×R)/(P+R)"),
        ("Confusion Matrix","Grid of actual vs predicted for all 3 classes","—"),
    ]
)
doc.add_paragraph()
h2("10.4  Confusion Matrix Interpretation")
body("The confusion matrix shows exactly where the classifier succeeds and where it makes mistakes:")
bullet("Diagonal cells (top-left to bottom-right): Correct predictions for each class.")
bullet("Off-diagonal cells: Misclassifications — most errors occur between adjacent classes (Affordable vs Mid Range).")
bullet("Premium class: Rarely confused with Affordable because price difference is very large.")
bullet("High diagonal values across all 3 classes = strong classifier performance.")
h2("10.5  Model Selection Summary")
add_table(
    ["Model","Task","R²/Accuracy","Recommended For"],
    [
        ("Simple Linear Regression","Price Prediction","~23%","Explanation/teaching only — not production"),
        ("Multiple Linear Regression","Price Prediction","~46%","Moderate accuracy baseline"),
        ("Random Forest Regressor","Price Prediction","~95%+","✅ Production use — highest accuracy"),
        ("Logistic Regression","Category Classification","High Accuracy","✅ Category badge in live predictor"),
    ]
)
doc.add_paragraph()
screenshot_box("Model Performance – MAE Comparison Bar Chart (All 3 Models)", 4)
doc.add_paragraph()
screenshot_box("Model Performance – R² Score Comparison + Full Model Cards", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# TASK 11 — DATA VISUALIZATION
# ═══════════════════════════════════════════════════════════════════════════
h1("Task 11:  Data Visualization & Dashboard Pages")
divider()
h2("11.1  Importance of Visualization")
body("Data visualization transforms complex numerical findings into intuitive, instantly understandable pictures. A well-designed chart communicates a key insight in under 3 seconds — something that paragraphs of text cannot achieve. This project uses Plotly for interactive charts and Streamlit for the overall dashboard layout.")
h2("11.2  Chart Types and Their Use")
add_table(
    ["Chart Type","Library","Used For","Dashboard Page"],
    [
        ("Bar Chart","Plotly Express","City prices, listing counts, furnishing premium","Overview, EDA, Model Performance, City Compare"),
        ("Line Chart","Plotly Express","Property value trend by age","Overview"),
        ("Donut / Pie Chart","Plotly Express","Property type distribution, price categories","Overview, EDA"),
        ("Scatter Plot","Plotly Express","Area vs Price correlation","EDA (data_analysis.py)"),
        ("Heatmap","Plotly Graph Objects","Confusion matrix visualization","Model Performance"),
        ("Grouped Bar","Plotly Express","City comparison charts","City Comparison"),
        ("Horizontal Bar","Plotly Express","Top 10 expensive localities","EDA (data_analysis.py)"),
    ]
)
doc.add_paragraph()
h2("11.3  Dashboard Design System")
body("The dashboard follows a premium, consistent design language:")
add_table(
    ["Design Element","Value/Choice","Reason"],
    [
        ("Primary Color","#31572C (Dark Forest Green)","Represents nature and trustworthiness"),
        ("Accent Color","#B08E66 (Warm Tan/Gold)","Luxury feel — real estate premium"),
        ("Background","#EAE4D3 (Warm Cream)","Easy on eyes; reduces eye strain"),
        ("Sidebar Background","#0A110D (Nearly Black)","High contrast with cream main area"),
        ("Heading Font","Playfair Display (Serif)","Elegant and editorial"),
        ("Body Font","Inter (Sans-serif)","Clean, modern, highly readable"),
        ("Font Source","Google Fonts CDN","Loaded automatically at app startup"),
    ]
)
doc.add_paragraph()
h2("11.4  Overview Page")
body("The Overview page is the landing page of the dashboard. It provides an instant market snapshot with 4 KPI metric cards at the top followed by three core charts.")
bullet("KPI 1: Average Price across all 2,500 listings — formatted as ₹X.XX Crore or ₹X.XX Lakhs.")
bullet("KPI 2: Total Listings — total count loaded from the dataset.")
bullet("KPI 3: Most Expensive City — auto-computed by groupby().mean().idxmax().")
bullet("KPI 4: Average Rate per Sq.Ft — price_per_sqft column mean.")
screenshot_box("Overview Page – 4 KPI Cards + Average Price by City Bar Chart", 5)
doc.add_paragraph()
screenshot_box("Overview Page – Price Trend by Age (Line) + Property Type Distribution (Donut)", 5)
pb()
h2("11.5  City Comparison Page")
body("The City Comparison page allows users to select any two Gujarat cities from dropdown menus and compare them side by side across multiple dimensions in real time.")
bullet("3 comparison metric pairs: Average Price, Price per Sq.Ft, Average Area.")
bullet("Chart 1: Average Price by Property Type — grouped bar chart for both cities.")
bullet("Chart 2: Average Price by Locality Tier — grouped bar chart showing Prime vs Mid vs Developing.")
bullet("All charts update dynamically when the city selection changes — powered by Streamlit's reactive state.")
screenshot_box("City Comparison Page – 3 Metric Pairs + Price by Property Type Chart", 5)
doc.add_paragraph()
screenshot_box("City Comparison Page – Price by Locality Tier Grouped Bar Chart", 4)
doc.add_paragraph()
h2("11.6  Live Price Prediction Page")
body("The Live Price Prediction page is the most interactive section. Users fill in 8 property features using dropdowns and number inputs. The Random Forest model instantly returns:")
bullet("Estimated Market Value — displayed in a dark luxury card with large formatted price.")
bullet("Price Range — a ±7% confidence band (lower bound to upper bound).")
bullet("Price Category Badge — 🟢 Affordable / 🟡 Mid Range / 🔴 Premium.")
bullet("Price Breakdown — insight card explaining key factors affecting this specific prediction.")
screenshot_box("Live Price Prediction – Full Prediction Result Screen", 6)
doc.add_paragraph()
h2("11.7  Chatbot Assistant Page")
body("The Chatbot Assistant page embeds a Botpress-powered AI chatbot widget directly inside the Streamlit dashboard. The chatbot can answer natural language questions about Gujarat property prices, investment advice, and platform features.")
bullet("Quick answer chips: Pre-built questions like 'What is the average price in Ahmedabad?'")
bullet("Embedded via Botpress CDN JavaScript injected into an HTML component.")
bullet("Full setup instructions available in chatbot/botpress_setup.md within the project.")
screenshot_box("Chatbot Assistant – AI Chat Interface Embedded in Dashboard", 5)
pb()

# ═══════════════════════════════════════════════════════════════════════════
# CONCLUSION
# ═══════════════════════════════════════════════════════════════════════════
h1("Project Conclusion & Future Scope")
divider()
h2("Conclusion")
body("This project successfully demonstrates a complete end-to-end data analytics and machine learning workflow applied to the Gujarat real estate market. Starting from raw dataset understanding and systematic exploratory data analysis, through outlier handling, statistical spread analysis, automated EDA, regression modeling, classification, and final model evaluation — every standard phase of the data science lifecycle has been covered in depth.")
body("The Random Forest Regressor emerged as the clear winning model with an R² Score exceeding 95% on the unseen test data — far outperforming both Simple and Multiple Linear Regression models. The Logistic Regression classifier successfully categorizes properties into Affordable, Mid Range, and Premium segments with high accuracy.")
body("The Streamlit dashboard makes all findings accessible to non-technical users through clean, interactive visualizations, a live AI price estimator, and a Botpress-powered chatbot assistant — making this a complete, production-quality data analytics project.")
h2("Key Achievements")
bullet("Built and evaluated 3 regression models (SLR, MLR, Random Forest) and 1 classification model.")
bullet("Achieved 95%+ R² Score with the Random Forest model on a 500-record test set.")
bullet("Created 13 automated chart functions covering univariate, bivariate, and multivariate analysis.")
bullet("Deployed a live 6-page interactive Streamlit web dashboard with premium UI/UX design.")
bullet("Implemented a real-time AI price estimator with ±7% confidence range.")
h2("Future Scope")
bullet("Data Expansion: Collect actual real-world property listing data via web scraping or real estate APIs.")
bullet("Model Upgrade: Test XGBoost, LightGBM, or Neural Networks for potentially higher accuracy.")
bullet("More Cities: Expand beyond Gujarat to cover Mumbai, Pune, Bangalore, or Chennai.")
bullet("Time Series: Add property price trend forecasting using ARIMA or Prophet models.")
bullet("Deployment: Host the dashboard on Streamlit Cloud or AWS for public access.")
bullet("User Authentication: Add login and personalization features for returning users.")
bullet("Smart Chatbot: Upgrade Botpress chatbot to GPT-4 backed assistant with live data lookup.")
screenshot_box("Final Dashboard – Overview Page (Complete Final View)", 7)
doc.add_paragraph()
body("— End of Documentation —", bold=True)

# ── save ──────────────────────────────────────────────────────────────────────
out = r"d:\pythonprojects\House_price\Gujarat_RE_Documentation_32pages.docx"
doc.save(out)
print(f"\n✅  Saved: {out}")
