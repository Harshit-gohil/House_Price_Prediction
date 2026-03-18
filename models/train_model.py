import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, accuracy_score, classification_report, confusion_matrix

os.makedirs('data', exist_ok=True)
os.makedirs('models', exist_ok=True)

def generate_gujarat_data(n_samples=2500):
    np.random.seed(42)
    
    cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot', 'Gandhinagar', 'Bhavnagar', 'Jamnagar']
    prop_types = ['Apartment', 'Villa', 'Row House']
    furnishing = ['Furnished', 'Semi-Furnished', 'Unfurnished']
    parking_opts = ['Yes', 'No']
    tiers = ['Prime', 'Mid', 'Developing']
    
    localities = {
        'Ahmedabad': ['Satellite', 'Prahlad Nagar', 'Bodakdev', 'Bopal', 'Ghatlodia'],
        'Surat': ['Vesu', 'Adajan', 'Varachha', 'Piplod', 'Katargam'],
        'Vadodara': ['Alkapuri', 'Gotri', 'Sayajigunj', 'Vasna', 'Manjalpur'],
        'Rajkot': ['Kalavad Road', 'Yagnik Road', 'Race Course', 'Raiya Road', 'Mavdi'],
        'Gandhinagar': ['Sector 11', 'Sector 21', 'Sargasan', 'Kudasan', 'Raysan'],
        'Bhavnagar': ['Kaliabid', 'Waghawadi Road', 'Vidhyanagar', 'Ghogha Circle', 'Takhteshwar'],
        'Jamnagar': ['Park Colony', 'Patel Colony', 'Summair Club Road', 'Indraprasth', 'Digvijay Plot']
    }
    
    city_base_psqft = {
        'Ahmedabad': 5200, 'Surat': 4800, 'Vadodara': 4200,
        'Rajkot': 3800, 'Gandhinagar': 4500, 'Bhavnagar': 3200, 'Jamnagar': 3500
    }
    
    data = []
    for _ in range(n_samples):
        city = np.random.choice(cities)
        locality = np.random.choice(localities[city])
        area_sqft = np.random.randint(600, 5000)
        prop_type = np.random.choice(prop_types)
        furnish = np.random.choice(furnishing)
        parking = np.random.choice(parking_opts)
        tier = np.random.choice(tiers)
        metro_distance = np.round(np.random.uniform(0.5, 15.0), 1)
        highway_distance = np.round(np.random.uniform(1.0, 20.0), 1)
        property_age = np.random.randint(0, 30)
        
        psqft = city_base_psqft[city]
        
        tier_mult = {'Prime': 1.5, 'Mid': 1.0, 'Developing': 0.7}
        psqft *= tier_mult[tier]
        
        type_mult = {'Apartment': 1.0, 'Villa': 1.8, 'Row House': 1.3}
        psqft *= type_mult[prop_type]
        
        psqft *= (1 - (metro_distance * 0.005))
        psqft *= (1 - (property_age * 0.005))
        
        base_price = area_sqft * psqft
        
        if furnish == 'Furnished': base_price += 800000
        elif furnish == 'Semi-Furnished': base_price += 400000
        
        if parking == 'Yes': base_price += 300000
        
        price = int(base_price * np.random.uniform(0.95, 1.05))
        price_per_sqft = int(price / area_sqft)
        
        data.append([city, locality, area_sqft, price, price_per_sqft, prop_type, furnishing[furnishing.index(furnish)], parking_opts[parking_opts.index(parking)], metro_distance, highway_distance, tier, property_age])
        
    df = pd.DataFrame(data, columns=['city', 'locality', 'area_sqft', 'price', 'price_per_sqft', 'property_type', 'furnishing', 'parking', 'metro_distance', 'highway_distance', 'locality_tier', 'property_age'])
    df.to_csv('data/gujarat_housing_data.csv', index=False)
    print("Dataset generated with new features.")
    return df

def generate_models():
    df = pd.read_csv('data/gujarat_housing_data.csv')
    
    def classify_price(p):
        if p < 5000000: return 'Affordable'
        elif p <= 15000000: return 'Mid Range'
        else: return 'Premium'
    
    df['price_category'] = df['price'].apply(classify_price)
    
    encoders = {}
    cat_cols = ['city', 'locality', 'property_type', 'furnishing', 'parking', 'locality_tier']
    df_encoded = df.copy()
    for col in cat_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df[col])
        encoders[col] = le
        
    price_cat_encoder = LabelEncoder()
    df_encoded['price_category_encoded'] = price_cat_encoder.fit_transform(df_encoded['price_category'])
    encoders['price_category'] = price_cat_encoder
    
    joblib.dump(encoders, 'models/guj_encoders.pkl')
    
    y = df_encoded['price']
    
    # 1. Simple Linear Regression
    X_simple = df_encoded[['area_sqft']]
    X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_simple, y, test_size=0.2, random_state=42)
    slr = LinearRegression()
    slr.fit(X_train_s, y_train_s)
    
    # 2. Multiple Linear Regression
    mlr_features = ['area_sqft', 'metro_distance', 'highway_distance', 'property_age', 'parking', 'furnishing']
    X_mlr = df_encoded[mlr_features]
    X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(X_mlr, y, test_size=0.2, random_state=42)
    mlr = LinearRegression()
    mlr.fit(X_train_m, y_train_m)
    joblib.dump(mlr, 'models/regression_model.pkl')
    
    # 3. Random Forest Regressor
    rf_features = ['city', 'locality', 'area_sqft', 'property_type', 'furnishing', 'parking', 'metro_distance', 'highway_distance', 'locality_tier', 'property_age']
    X_rf = df_encoded[rf_features]
    X_train_rf, X_test_rf, y_train_rf, y_test_rf = train_test_split(X_rf, y, test_size=0.2, random_state=42)
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train_rf, y_train_rf)
    joblib.dump(rf, 'models/rf_model.pkl')
    
    # 4. Classification Model
    X_clf = df_encoded[rf_features]
    y_clf = df_encoded['price_category_encoded']
    X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_clf, y_clf, test_size=0.2, random_state=42)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_train_c, y_train_c)
    joblib.dump(clf, 'models/classifier_model.pkl')
    
    # Metrics
    metrics = {}
    preds_slr = slr.predict(X_test_s)
    preds_mlr = mlr.predict(X_test_m)
    preds_rf = rf.predict(X_test_rf)
    
    metrics['slr'] = {'mae': mean_absolute_error(y_test_s, preds_slr), 'mse': mean_squared_error(y_test_s, preds_slr), 'r2': r2_score(y_test_s, preds_slr)}
    metrics['mlr'] = {'mae': mean_absolute_error(y_test_m, preds_mlr), 'mse': mean_squared_error(y_test_m, preds_mlr), 'r2': r2_score(y_test_m, preds_mlr)}
    metrics['rf'] = {'mae': mean_absolute_error(y_test_rf, preds_rf), 'mse': mean_squared_error(y_test_rf, preds_rf), 'r2': r2_score(y_test_rf, preds_rf)}
    
    preds_c = clf.predict(X_test_c)
    metrics['clf'] = {
        'accuracy': accuracy_score(y_test_c, preds_c),
        'report': classification_report(y_test_c, preds_c, target_names=price_cat_encoder.classes_, output_dict=True),
        'confusion_matrix': confusion_matrix(y_test_c, preds_c).tolist()
    }
    
    joblib.dump(metrics, 'models/metrics.pkl')
    print("Models trained and exported.")

if __name__ == "__main__":
    generate_gujarat_data()
    generate_models()
