import streamlit as st
from pymongo import MongoClient
import bcrypt

# --- MongoDB Connection ---
def get_db():
    mongo_uri = st.secrets["mongo"]["uri"]
    db_name = st.secrets["mongo"]["database"]
    client = MongoClient(mongo_uri)
    return client[db_name]

# --- User Management ---
def create_user(username, password, role="user"):
    db = get_db()
    users = db["users"]
    if users.find_one({"username": username}):
        return False, "User already exists!"
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    users.insert_one({"username": username, "password": hashed_pw, "role": role})
    return True, "User created successfully!"

def authenticate_user(username, password):
    db = get_db()
    user = db["users"].find_one({"username": username})
    if user and bcrypt.checkpw(password.encode(), user["password"]):
        return user
    return None

# --- Product Management ---
def add_product(name, price):
    db = get_db()
    products = db["products"]
    if products.find_one({"name": name}):
        return False, "Product already exists!"
    products.insert_one({"name": name, "price": price})
    return True, "Product added successfully!"

def get_all_products():
    db = get_db()
    return list(db["products"].find({}, {"_id": 0}))

# --- Default Admin ---
def create_admin():
    db = get_db()
    if not db["users"].find_one({"username": "bhumika"}):
        hashed_pw = bcrypt.hashpw("bhumika01".encode(), bcrypt.gensalt())
        db["users"].insert_one({"username": "bhumika", "password": hashed_pw, "role": "admin"})

# --- Insert 20 Sample Products ---
def insert_sample_products():
    db = get_db()
    products = db["products"]
    if products.count_documents({}) == 0:
        sample_data = [
            {"name": "Wireless Mouse", "price": 15.99},
            {"name": "Mechanical Keyboard", "price": 45.50},
            {"name": "USB-C Cable", "price": 9.99},
            {"name": "Bluetooth Headphones", "price": 39.99},
            {"name": "Laptop Stand", "price": 25.00},
            {"name": "HDMI Cable", "price": 7.99},
            {"name": "Smart Watch", "price": 79.00},
            {"name": "External Hard Drive 1TB", "price": 59.99},
            {"name": "Wireless Charger", "price": 19.99},
            {"name": "Portable Speaker", "price": 29.99},
            {"name": "USB Flash Drive 64GB", "price": 12.50},
            {"name": "Gaming Mouse Pad", "price": 8.99},
            {"name": "LED Desk Lamp", "price": 22.99},
            {"name": "Noise Cancelling Earbuds", "price": 49.99},
            {"name": "Laptop Backpack", "price": 39.50},
            {"name": "Smartphone Tripod", "price": 14.75},
            {"name": "Wireless Keyboard", "price": 28.99},
            {"name": "Bluetooth Speaker Mini", "price": 24.50},
            {"name": "Power Bank 10000mAh", "price": 18.00},
            {"name": "USB Hub 4-Port", "price": 10.99},
        ]
        products.insert_many(sample_data)
        print("✅ Inserted 20 sample products into MongoDB.")
