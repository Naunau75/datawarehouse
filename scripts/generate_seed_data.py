import pandas as pd
import random
from faker import Faker
from sqlalchemy import create_engine
import numpy as np
import datetime
import os

# Set seed for reproducibility
random.seed(42)
np.random.seed(42)
Faker.seed(42)

fake = Faker('fr_FR')

# --- Configurations ---
NUM_CUSTOMERS = 10000
NUM_PRODUCTS = 500
NUM_ORDERS = 50000
CATEGORIES = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books']
START_DATE = datetime.date(2022, 1, 1)
END_DATE = datetime.date(2023, 12, 31)

# DB config: Allow connection from Host (localhost) or inside another Docker container
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = 'admin'
DB_PASSWORD = 'password'
DB_NAME = 'ecommerce_dw'
DB_PORT = '5432'

print("Generating Data. This might take a few minutes...")

# --- 1. Generate Customers ---
def generate_customers(n):
    customers = []
    for i in range(1, n + 1):
        created_at = fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
        customers.append({
            'id': i,
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'email': fake.unique.email(),
            'phone': fake.phone_number(),
            'address': fake.street_address(),
            'city': fake.city(),
            'country': 'France',
            'updated_at': created_at # Using created as first update
        })
    df = pd.DataFrame(customers)

    # Inject SCD Type 2 Scenario: 50% of customers moved and updated their address later
    moved_customers = df.sample(frac=0.5, random_state=42).copy()
    moved_customers['address'] = [fake.street_address() for _ in range(len(moved_customers))]
    moved_customers['city'] = [fake.city() for _ in range(len(moved_customers))]
    # updated_at is later than local created
    moved_customers['updated_at'] = moved_customers['updated_at'] + pd.to_timedelta(np.random.randint(30, 365, len(moved_customers)), unit='d')
    # Concatenate back
    df = pd.concat([df, moved_customers], ignore_index=True)
    return df

# --- 2. Generate Products ---
def generate_products(n):
    products = []
    for i in range(1, n + 1):
        cost = round(random.uniform(5.0, 500.0), 2)
        price = round(cost * random.uniform(1.2, 3.0), 2) # profit margin
        products.append({
            'id': i,
            'name': fake.catch_phrase(),
            'category': random.choice(CATEGORIES),
            'brand': fake.company(),
            'price': price,
            'cost': cost
        })
    return pd.DataFrame(products)

# --- 3. Generate Orders & Order Items ---
def generate_orders_and_items(num_orders, num_customers, products_df):
    orders = []
    order_items = []
    
    product_ids = products_df['id'].tolist()
    product_prices = products_df.set_index('id')['price'].to_dict()
    
    statuses = ['completed', 'completed', 'completed', 'returned', 'processing']

    item_id_counter = 1
    
    for order_id in range(1, num_orders + 1):
        customer_id = random.randint(1, num_customers)
        order_date = fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
        status = random.choice(statuses)
        
        # Decide how many items in this order
        num_items_in_order = random.randint(1, 5)
        order_total = 0.0
        
        # Generate the items
        for _ in range(num_items_in_order):
            product_id = random.choice(product_ids)
            quantity = random.randint(1, 3)
            unit_price = product_prices[product_id]
            order_total += unit_price * quantity
            
            order_items.append({
                'id': item_id_counter,
                'order_id': order_id,
                'product_id': product_id,
                'quantity': quantity,
                'unit_price': unit_price
            })
            item_id_counter += 1
            
        # Append order
        orders.append({
            'id': order_id,
            'customer_id': customer_id,
            'status': status,
            'created_at': order_date,
            'total_amount': order_total
        })

    return pd.DataFrame(orders), pd.DataFrame(order_items)


print("Generate Dimensions...")
df_customers = generate_customers(NUM_CUSTOMERS)
df_products = generate_products(NUM_PRODUCTS)

print("Generate Facts (Orders and Items)...")
df_orders, df_order_items = generate_orders_and_items(NUM_ORDERS, NUM_CUSTOMERS, df_products)

# --- Load into Data Warehouse ---
connection_url = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
print(f"Connecting to database: {connection_url}")

try:
    engine = create_engine(connection_url)
    
    print("Loading customers to raw.customers...")
    df_customers.to_sql('customers', engine, schema='raw', if_exists='replace', index=False)
    
    print("Loading products to raw.products...")
    df_products.to_sql('products', engine, schema='raw', if_exists='replace', index=False)
    
    print("Loading orders to raw.orders...")
    df_orders.to_sql('orders', engine, schema='raw', if_exists='replace', index=False)
    
    print("Loading order items to raw.order_items...")
    df_order_items.to_sql('order_items', engine, schema='raw', if_exists='replace', index=False)

    print("✅ Seed data generated and loaded successfully into raw schema.")
    
except Exception as e:
    print(f"❌ Error connecting to or inserting into the database: {e}")
    print("Make sure PostgreSQL is running and accessible.")
