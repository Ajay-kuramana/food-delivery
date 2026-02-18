import pandas as pd
import sqlite3

print("Starting data merge process...")

orders_df = pd.read_csv("orders.csv")
print("Orders loaded")

users_df = pd.read_json("users.json")
print("Users loaded")

conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

with open("restaurants.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

cursor.executescript(sql_script)
print("Restaurant SQL executed")

restaurants_df = pd.read_sql_query(
    "SELECT * FROM restaurants", conn
)
print("Restaurants loaded")

final_df = orders_df \
    .merge(users_df, on="user_id", how="left") \
    .merge(restaurants_df, on="restaurant_id", how="left")


final_df.to_csv(
    "final_food_delivery_dataset.csv",
    index=False
)

print(" Final dataset created: final_food_delivery_dataset.csv")
