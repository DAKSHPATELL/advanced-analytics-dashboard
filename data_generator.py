import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_supply_chain_data(n_records=10000):
    """
    Generates a complex dataset representing a global supply chain.
    Includes: Date, Region, Product, Sales, Inventory, Shipping Cost, Delivery Time, Lat/Lon.
    """
    print("Generating synthetic supply chain data...")
    
    products = ['Electronics', 'Furniture', 'Clothing', 'Auto Parts', 'Medical Supplies']
    regions = {
        'North America': {'lat': 40.0, 'lon': -100.0},
        'Europe': {'lat': 50.0, 'lon': 10.0},
        'Asia': {'lat': 30.0, 'lon': 100.0},
        'South America': {'lat': -15.0, 'lon': -60.0}
    }
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for _ in range(n_records):
        region_name = random.choice(list(regions.keys()))
        base_lat = regions[region_name]['lat']
        base_lon = regions[region_name]['lon']
        
        # Add random jitter to coordinates to simulate different warehouses/stores
        lat = base_lat + np.random.normal(0, 5)
        lon = base_lon + np.random.normal(0, 10)
        
        date = start_date + timedelta(days=random.randint(0, 365*2))
        product = random.choice(products)
        
        # Complex relationships
        sales = np.random.lognormal(mean=5, sigma=1) * (1.2 if product == 'Electronics' else 0.8)
        inventory = np.random.randint(0, 1000)
        shipping_cost = sales * 0.05 + np.random.uniform(0, 20)
        delivery_days = np.random.poisson(lam=5)
        
        # Anomalies (for fraud/risk detection later)
        is_delayed = 1 if delivery_days > 10 else 0
        
        data.append({
            'Date': date,
            'Region': region_name,
            'Latitude': lat,
            'Longitude': lon,
            'Product': product,
            'Sales': round(sales, 2),
            'Inventory': inventory,
            'Shipping_Cost': round(shipping_cost, 2),
            'Delivery_Days': delivery_days,
            'Is_Delayed': is_delayed
        })
        
    df = pd.DataFrame(data)
    df = df.sort_values('Date').reset_index(drop=True)
    print(f"Generated {len(df)} records.")
    return df

if __name__ == "__main__":
    df = generate_supply_chain_data()
    df.to_csv("supply_chain_data.csv", index=False)
    print("Saved to supply_chain_data.csv")
