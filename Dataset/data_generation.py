# Importing important libraries and modules
import random
import pandas as pd

from faker import Faker
from pathlib import Path
from datetime import datetime, timedelta

# Setting up the Path and Faker Library
SEED = 42
CUSTOMER_COUNT = 1_000
PRODUCT_COUNT = 200
STORE_COUNT = 10
ORDER_COUNT = 5_000
WEBSITE_EVENT_COUNT = 10_000

random.seed(SEED)
Faker.seed(SEED)
fake = Faker("en_IN")
fake.seed_instance(SEED)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "Data"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Customers dataset
customers = []

for i in range(1, CUSTOMER_COUNT + 1):
    customers.append(
        {
            "customer_id": f"CUST{i:05d}",
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.unique.email(),
            "phone_number": fake.phone_number(),
            "city": fake.city(),
            "state": fake.state(),
            "country": "India",
            "registration_date": fake.date_between(start_date="-3y", end_date="today"),
        }
    )

customers_df = pd.DataFrame(customers)

# Products Dataset
product_catalog = {
    "Electronics": {
        "Samsung": ["Galaxy S25", "Galaxy S24 Ultra", "Galaxy Tab S10", "Galaxy Buds3", "Odyssey Gaming Monitor"],
        "Apple": ["iPhone 16", "iPhone 16 Pro", "MacBook Air M4", "iPad Air", "Apple Watch Series 10"],
        "Sony": ["WH-1000XM5 Headphones", "PlayStation 5", "Bravia 4K TV", "WF-1000XM5 Earbuds"],
        "Dell": ["Inspiron 15", "XPS 13", "Alienware Gaming Laptop", "Latitude 5450"],
    },
    "Clothing": {
        "Nike": ["Dri-FIT Training T-Shirt", "Sportswear Club Hoodie", "Air Max Trousers", "Running Jacket"],
        "Adidas": ["Essentials Hoodie", "Originals Track Pants", "3-Stripes T-Shirt", "Training Jacket"],
        "Puma": ["Graphic Logo T-Shirt", "Athletic Training Hoodie", "Sports Track Pants"],
    },
    "Home Appliances": {
        "Samsung": ["Bespoke Refrigerator", "EcoBubble Washing Machine", "WindFree Air Conditioner"],
        "LG": ["Inverter Refrigerator", "Smart Front Load Washer", "DualCool Air Conditioner", "OLED Smart TV"],
        "Sony": ["Bravia Smart TV", "Home Theatre System", "Soundbar HT-S2000"],
    },
    "Beauty": {
        "Nivea": ["Soft Moisturizing Cream", "Men Deep Face Wash", "Sun Protect Lotion"],
        "Lakme": ["Absolute Matte Lipstick", "9to5 Primer", "Sun Expert Sunscreen"],
        "L'Oreal": ["Revitalift Night Cream", "Total Repair Shampoo", "Extraordinary Oil Serum"],
    },
    "Sports": {
        "Nike": ["Air Zoom Pegasus", "Metcon Training Shoes", "Dri-FIT Running Shorts"],
        "Adidas": ["Ultraboost Running Shoes", "Predator Football Boots", "Training Football"],
        "Puma": ["Future Football Boots", "Velocity Running Shoes", "Training Basketball"],
    },
    "Books": {
        "Penguin": ["The Alchemist", "Atomic Habits", "Rich Dad Poor Dad"],
        "HarperCollins": ["Ikigai", "The Psychology of Money", "The Subtle Art of Not Giving a F*ck"],
        "Oxford": ["Oxford Advanced Learner's Dictionary", "Introduction to Algorithms", "Computer Science Fundamentals"],
    },
}

price_ranges = {
    "Electronics": (10_000, 150_000),
    "Clothing": (300, 10_000),
    "Home Appliances": (2_000, 100_000),
    "Beauty": (100, 5_000),
    "Sports": (500, 20_000),
    "Books": (150, 3_000),
}

variant_options = {
    "Electronics": ["128GB", "256GB", "512GB", "Black", "Silver", "Standard", "Pro"],
    "Clothing": ["Small", "Medium", "Large", "XL", "Black", "Navy"],
    "Home Appliances": ["200L", "300L", "1.5 Ton", "2 Ton", "Standard", "Premium"],
    "Beauty": ["50ml", "100ml", "200ml", "Pack of 2", "Pack of 3"],
    "Sports": ["Size 7", "Size 8", "Size 9", "Size 10", "Medium", "Large"],
    "Books": ["Paperback", "Hardcover", "Revised Edition", "Illustrated Edition"],
}

product_options = []
for category, brands in product_catalog.items():
    for brand, model_names in brands.items():
        for model_name in model_names:
            for variant in variant_options[category]:
                product_options.append((category, brand, model_name, variant))

if len(product_options) < PRODUCT_COUNT:
    raise ValueError(
        f"Product catalog has only {len(product_options)} unique variants; "
        f"{PRODUCT_COUNT} are required."
    )

selected_products = random.sample(product_options, PRODUCT_COUNT)
products = []
for i, (category, brand, model_name, variant) in enumerate(selected_products, 1):
    min_price, max_price = price_ranges[category]
    unit_price = random.randint(min_price, max_price)
    cost_price = round(unit_price * random.uniform(0.50, 0.80), 2)

    products.append(
        {
            "product_id": f"PROD{i:04d}",
            "product_name": f"{model_name} - {variant}",
            "category": category,
            "brand": brand,
            "unit_price": unit_price,
            "cost_price": cost_price,
            "created_at": fake.date_time_between(start_date="-3y", end_date="now"),
        }
    )
products_df = pd.DataFrame(products)

# Stores Dataset
stores = []
for i in range(1, STORE_COUNT + 1):
    city = fake.unique.city()
    stores.append(
        {
            # Important: use i, not the constant 1, to create unique store IDs.
            "store_id": f"STORE{i:03d}",
            "store_name": f"ShopSphere {city} Store",
            "city": city,
            "state": fake.state(),
            "country": "India",
            "opening_date": fake.date_between(start_date="-3y", end_date="today"),
        }
    )
stores_df = pd.DataFrame(stores)

# Stores and Stores Items
orders = []
order_items = []
channels = ["ONLINE", "MOBILE", "IN_STORE"]
order_statuses = ["DELIVERED", "SHIPPED", "PROCESSING", "CANCELLED", "RETURNED"]

customer_ids = customers_df["customer_id"].tolist()
store_ids = stores_df["store_id"].tolist()
product_ids = products_df["product_id"].tolist()
product_price_lookup = products_df.set_index("product_id")["unit_price"].to_dict()

for i in range(1, ORDER_COUNT + 1):
    order_id = f"ORD{i:06d}"
    channel = random.choice(channels)
    customer_id = random.choice(customer_ids)

    store_id = random.choice(store_ids) if channel == "IN_STORE" else None
    order_date = fake.date_time_between(start_date="-1y", end_date="now")

    selected_product_ids = random.sample(product_ids, random.randint(1, 4))
    order_total = 0.0

    for line_number, product_id in enumerate(selected_product_ids, 1):
        unit_price = float(product_price_lookup[product_id])
        quantity = random.randint(1, 5)
        item_total = round(unit_price * quantity, 2)
        order_total += item_total

        order_items.append(
            {
                "order_item_id": f"ITEM{i:06d}_{line_number}",
                "order_id": order_id,
                "product_id": product_id,
                "quantity": quantity,
                "unit_price": unit_price,
                "item_total": item_total,
            }
        )

    orders.append(
        {
            "order_id": order_id,
            "customer_id": customer_id,
            "store_id": store_id,
            "order_date": order_date,
            "channel": channel,
            "order_status": random.choice(order_statuses),
            "total_amount": round(order_total, 2),
        }
    )

orders_df = pd.DataFrame(orders)
order_items_df = pd.DataFrame(order_items)

# Payments Dataset
payments = []
now = datetime.now()
for payment_number, order in enumerate(orders_df.to_dict("records"), 1):
    payment_timestamp = order["order_date"] + timedelta(minutes=random.randint(1, 60))
    payment_timestamp = min(payment_timestamp, now)

    payments.append(
        {
            "payment_id": f"PAY{payment_number:06d}",
            "order_id": order["order_id"],
            "payment_date": payment_timestamp,
            "payment_method": random.choice(["UPI", "CARD", "CASH", "WALLET"]),
            "amount": order["total_amount"],
            "payment_status": random.choices(
                ["SUCCESS", "FAILED", "REFUNDED"], weights=[90, 7, 3]
            )[0],
        }
    )
payments_df = pd.DataFrame(payments)

# Inventory Dataset
inventory = []
for product in products_df.to_dict("records"):
    for store in stores_df.to_dict("records"):
        inventory.append(
            {
                "inventory_id": f"INV{len(inventory) + 1:06d}",
                "product_id": product["product_id"],
                "store_id": store["store_id"],
                "stock_quantity": random.randint(0, 500),
                "reorder_level": random.randint(10, 50),
                "updated_at": fake.date_time_between(start_date="-30d", end_date="now"),
            }
        )

inventory_df = pd.DataFrame(inventory)

# Website Events Dataset
website_events = []
event_types = ["VIEW", "ADD_TO_CART", "PURCHASE"]

for i in range(1, WEBSITE_EVENT_COUNT + 1):
    website_events.append(
        {
            "event_id": f"EVT{i:07d}",
            "customer_id": random.choice(customer_ids) if random.random() > 0.15 else None,
            "session_id": f"SESSION{random.randint(1, 3000):05d}",
            "product_id": random.choice(product_ids) if random.random() > 0.10 else None,
            "event_type": random.choice(event_types),
            "event_timestamp": fake.date_time_between(start_date="-90d", end_date="now"),
            "device_type": random.choice(["MOBILE", "DESKTOP", "TABLET"]),
        }
    )

website_events_df = pd.DataFrame(website_events)

# Vadlidation before Export
def validate_datasets(datasets):
    """Raise an error if key relationships or core business rules are broken."""
    errors = []

    primary_keys = {
        "customers": "customer_id",
        "products": "product_id",
        "stores": "store_id",
        "orders": "order_id",
        "order_items": "order_item_id",
        "payments": "payment_id",
        "inventory": "inventory_id",
        "website_events": "event_id",
    }

    for dataset_name, key in primary_keys.items():
        df = datasets[dataset_name]
        if df[key].isna().any():
            errors.append(f"{dataset_name}.{key} contains null values")
        if df[key].duplicated().any():
            errors.append(f"{dataset_name}.{key} contains duplicate values")

    customer_set = set(datasets["customers"]["customer_id"])
    product_set = set(datasets["products"]["product_id"])
    store_set = set(datasets["stores"]["store_id"])
    order_set = set(datasets["orders"]["order_id"])

    orders_df_local = datasets["orders"]
    items_df_local = datasets["order_items"]

    if not orders_df_local["customer_id"].isin(customer_set).all():
        errors.append("orders contains an invalid customer_id")
    if not orders_df_local.loc[orders_df_local["store_id"].notna(), "store_id"].isin(store_set).all():
        errors.append("orders contains an invalid store_id")
    if not items_df_local["order_id"].isin(order_set).all():
        errors.append("order_items contains an invalid order_id")
    if not items_df_local["product_id"].isin(product_set).all():
        errors.append("order_items contains an invalid product_id")

    for dataset_name in ["payments"]:
        if not datasets[dataset_name]["order_id"].isin(order_set).all():
            errors.append(f"{dataset_name} contains an invalid order_id")

    inventory_df_local = datasets["inventory"]
    if not inventory_df_local["product_id"].isin(product_set).all():
        errors.append("inventory contains an invalid product_id")
    if not inventory_df_local["store_id"].isin(store_set).all():
        errors.append("inventory contains an invalid store_id")
    if inventory_df_local.duplicated(["product_id", "store_id"]).any():
        errors.append("inventory contains duplicate product/store combinations")

    events_df_local = datasets["website_events"]
    if not events_df_local.loc[events_df_local["customer_id"].notna(), "customer_id"].isin(customer_set).all():
        errors.append("website_events contains an invalid customer_id")
    if not events_df_local.loc[events_df_local["product_id"].notna(), "product_id"].isin(product_set).all():
        errors.append("website_events contains an invalid product_id")

    calculated_item_totals = (
        items_df_local.assign(calculated_total=items_df_local["quantity"] * items_df_local["unit_price"])
        .groupby("order_id")["calculated_total"].sum()
    )
    recorded_order_totals = orders_df_local.set_index("order_id")["total_amount"]
    differences = (calculated_item_totals - recorded_order_totals).abs()
    if (differences > 0.01).any():
        errors.append("one or more order totals do not match their order item totals")

    if not datasets["products"]["product_name"].is_unique:
        errors.append("products contains duplicate product_name values")
    if (datasets["products"]["cost_price"] >= datasets["products"]["unit_price"]).any():
        errors.append("one or more product cost prices are not below selling prices")
    if (items_df_local["quantity"] <= 0).any():
        errors.append("order_items contains a quantity less than or equal to zero")
    if (inventory_df_local["stock_quantity"] < 0).any():
        errors.append("inventory contains negative stock")

    if errors:
        raise ValueError("Dataset validation failed:\n- " + "\n- ".join(errors))

# Exporting the Dtasets to the Output Directory
datasets = {
    "customers": customers_df,
    "products": products_df,
    "stores": stores_df,
    "orders": orders_df,
    "order_items": order_items_df,
    "payments": payments_df,
    "inventory": inventory_df,
    "website_events": website_events_df,
}

validate_datasets(datasets)

for name, dataframe in datasets.items():
    output_path = OUTPUT_DIR / f"{name}.csv"
    dataframe.to_csv(output_path, index=False)
    print(f"{name}: {len(dataframe):,} records saved -> {output_path}")

print("\nAll eight datasets generated and validation passed successfully!")

