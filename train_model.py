import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# Create directories
os.makedirs('data', exist_ok=True)
os.makedirs('models', exist_ok=True)

def generate_gujarat_data(n_samples=1500):
    np.random.seed(42)
    
    cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot', 'Gandhinagar', 'Bhavnagar']
    prop_types = ['Apartment', 'Villa', 'Row House']
    furnishing = ['Furnished', 'Semi-Furnished', 'Unfurnished']
    parking_opts = ['Yes', 'No']
    metro_opts = ['Yes', 'No']
    tiers = ['Prime', 'Mid', 'Developing']
    
    localities = {
        'Ahmedabad': ['Satellite', 'Prahlad Nagar', 'Bodakdev', 'Bopal', 'Ghatlodia'],
        'Surat': ['Vesu', 'Adajan', 'Varachha', 'Piplod', 'Katargam'],
        'Vadodara': ['Alkapuri', 'Gotri', 'Sayajigunj', 'Vasna', 'Manjalpur'],
        'Rajkot': ['Kalavad Road', 'Yagnik Road', 'Race Course', 'Raiya Road', 'Mavdi'],
        'Gandhinagar': ['Sector 11', 'Sector 21', 'Sargasan', 'Kudasan', 'Raysan'],
        'Bhavnagar': ['Kaliabid', 'Waghawadi Road', 'Vidhyanagar', 'Ghogha Circle', 'Takhteshwar']
    }
    
    # Base Price per Sqft by City/Tier
    city_base_psqft = {
        'Ahmedabad': 5200,
        'Surat': 4800,
        'Vadodara': 4200,
        'Rajkot': 3800,
        'Gandhinagar': 4500,
        'Bhavnagar': 3200
    }
    
    data = []
    for _ in range(n_samples):
        city = np.random.choice(cities)
        locality = np.random.choice(localities[city])
        area = np.random.randint(600, 5000)
        prop_type = np.random.choice(prop_types)
        furnish = np.random.choice(furnishing)
        parking = np.random.choice(parking_opts)
        metro = np.random.choice(metro_opts)
        tier = np.random.choice(tiers)
        
        # Base calculation
        psqft = city_base_psqft[city]
        
        # Tier multiplier
        tier_mult = {'Prime': 1.5, 'Mid': 1.0, 'Developing': 0.7}
        psqft *= tier_mult[tier]
        
        # Property Type multiplier
        type_mult = {'Apartment': 1.0, 'Villa': 1.8, 'Row House': 1.3}
        psqft *= type_mult[prop_type]
        
        base_price = area * psqft
        
        # Add-ons
        if furnish == 'Furnished': base_price += 800000
        elif furnish == 'Semi-Furnished': base_price += 300000
        
        if parking == 'Yes': base_price += 200000
        if metro == 'Yes': base_price *= 1.1  # 10% premium for metro proximity
        
        # Random noise
        base_price *= np.random.uniform(0.95, 1.05)
        
        data.append([city, locality, area, prop_type, furnish, parking, metro, tier, int(base_price)])
    
    df = pd.DataFrame(data, columns=['city', 'locality', 'area', 'property_type', 'furnishing', 'parking', 'near_metro', 'locality_tier', 'price'])
    df.to_csv('data/gujarat_housing_data.csv', index=False)
    print("Gujarat dataset generated.")
    return df

def train_gujarat_model():
    df = pd.read_csv('data/gujarat_housing_data.csv')
    
    encoders = {}
    cat_cols = ['city', 'locality', 'property_type', 'furnishing', 'parking', 'near_metro', 'locality_tier']
    
    df_encoded = df.copy()
    for col in cat_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df[col])
        encoders[col] = le
    
    joblib.dump(encoders, 'models/guj_encoders.pkl')
    
    X = df_encoded.drop('price', axis=1)
    y = df_encoded['price']
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    joblib.dump(model, 'models/guj_price_model.pkl')
    print("Gujarat price model trained.")

if __name__ == "__main__":
    generate_gujarat_data()
    train_gujarat_model()
