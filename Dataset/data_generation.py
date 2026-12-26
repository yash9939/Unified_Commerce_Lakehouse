# Importing important libraries and modules
import random
import pandas as pd

from faker import Faker
from pathlib import Path
from datetime import datetime, timedelta

# Setting up the Path and Faker Library
fake = Faker("en_IN")
fake.seed(42)
random.seed(42)

base_repo = Path(__file__).resolver().parent
output_repo = base_repo/"Data"
output_repo.mkdir(parents=True, exists_ok=True)

NUM_CUSTOMERS = 1000
NUM_PRODUCTS = 200
NUM_STORES = 10
NUM_ORDERS = 5000
NUM_WEBSITE_EVENTS = 10000


# Customers dataset
customers = []

for i in range(1, 1001):
    customers.append({
        "customer_id" : f"CUST{i:05d}",
        "first_name" : fake.first_name(),
        "last_name" : fake.last_name(),
        "email" : fake.unique.email(),
        "phone_number" : fake.phone_number(),
        "city" : fake.city(),
        "state" : fake.state(),
        "country" : "India",
        "registration_date" : fake.date.between(start_date="-3y", end_date="today"),
    })

    customers_df = pd.DataFrame(customers)

# Products Dataset

product_catalog = {
    "Electronics": {
        "Samsung": ["Galaxy S25", "Galaxy S24 Ultra", "Galaxy Tab S10", "Galaxy Buds3", "Odyssey Gaming Monitor"],
        "Apple": ["iPhone 16", "iPhone 16 Pro", "MacBook Air M4", "iPad Air", "Apple Watch Series 10"],
        "Sony": ["WH-1000XM5 Headphones", "PlayStation 5", "Bravia 4K TV", "WF-1000XM5 Earbuds"],
        "Dell": ["Inspiron 15", "XPS 13", "Alienware Gaming Laptop", "Latitude 5450"]
    },
    "Clothing": {
        "Nike": ["Dri-FIT Training T-Shirt", "Sportswear Club Hoodie", "Air Max Trousers", "Running Jacket"],
        "Adidas": ["Essentials Hoodie", "Originals Track Pants", "3-Stripes T-Shirt", "Training Jacket"],
        "Puma": ["Graphic Logo T-Shirt", "Athletic Training Hoodie", "Sports Track Pants"]
    },
    "Home Appliances": {
        "Samsung": ["Bespoke Refrigerator", "EcoBubble Washing Machine", "WindFree Air Conditioner"],
        "LG": ["Inverter Refrigerator", "Smart Front Load Washer", "DualCool Air Conditioner", "OLED Smart TV"],
        "Sony": ["Bravia Smart TV", "Home Theatre System", "Soundbar HT-S2000"]
    },
    "Beauty": {
        "Nivea": ["Soft Moisturizing Cream", "Men Deep Face Wash", "Sun Protect Lotion"],
        "Lakme": ["Absolute Matte Lipstick", "9to5 Primer", "Sun Expert Sunscreen"],
        "L'Oreal": ["Revitalift Night Cream", "Total Repair Shampoo", "Extraordinary Oil Serum"]
    },
    "Sports": {
        "Nike": ["Air Zoom Pegasus", "Metcon Training Shoes", "Dri-FIT Running Shorts"],
        "Adidas": ["Ultraboost Running Shoes", "Predator Football Boots", "Training Football"],
        "Puma": ["Future Football Boots", "Velocity Running Shoes", "Training Basketball"]
    },
    "Books": {
        "Penguin": ["The Alchemist", "Atomic Habits", "Rich Dad Poor Dad"],
        "Harper Collins": ["Ikigai", "The Psychology of Money", "The Subtle Art of Not Giving a F*ck"],
        "Oxford": ["    ", "Introduction to Algorithms", "Computer Science Fundamentals"]
    }
}

price_ranges = {
    "Electronics" : (10000, 90000),
    "Clothing" : (300, 10000),
    "Home Appliances" : (2000, 100000),
    "Beauty" : (100, 5000),
    "Sports" : (500, 20000),
    "Books" : (150, 3000)
}

products = []

for i in range(1, 201):
    category = random.choice(list(product_catalog.keys()))
    brand = random.choice(list(product_catalog[category].keys()))
    available_products = product_catalog[category][brand]
    product_name = random.choice(available_products)

    min_val, max_val = price_ranges[category]
    price = random.randint(min_val, max_val)

    products.append({
        "product_id" : f"PROD{i:04d}",
        "product_name" : product_name,
        "category" : category,
        "brand" : brand,
        "unit_price" : price,
        "cost_price" : round(price*random.uniform(0.5, 0.8)),
        "created_at" : fake.date_time_between(start_date="-3y", end_date="now")
    })

products_df = pd.DataFrame(products)

# Stores Dataset
stores = []

for i in range(1, 11):
    st_name = random.randint(1,5)

    stores.append({
        "store_id" : f"STORE{1:03d}",
        "store_name" : f"ShopeSphere Store {st_name}",
        "city" : fake.city(),
        "state" : fake.state(),
        "country" : "India",
        "opening_date" : fake.date_between(start_date="-3y", end_date="today")
    })

stores_df = pd.DataFrame(stores)


