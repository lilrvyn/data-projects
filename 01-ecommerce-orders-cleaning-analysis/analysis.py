"""Clean messy e-commerce orders and build KPIs. Run: python analysis.py"""
import pandas as pd

df = pd.read_csv("data/orders_messy.csv")
print(f"Raw rows: {len(df)}")

df = df.drop_duplicates(subset="order_id")
for col in ["customer_name", "city", "category", "product", "status"]:
    df[col] = df[col].astype(str).str.strip().str.title()
df["email"] = df["email"].fillna("").astype(str).str.strip().str.lower()
df["unit_price_mad"] = (df["unit_price_mad"].astype(str)
    .str.replace("MAD", "", regex=False).str.replace(" ", "", regex=False)
    .str.replace(",", "", regex=False).astype(float))
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True, format="mixed")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(1).astype(int)
df["revenue_mad"] = df["quantity"] * df["unit_price_mad"]
df = df.sort_values("order_date")
df.to_csv("data/orders_cleaned.csv", index=False)

valid = df[df["status"].isin(["Delivered", "Shipped"])]
print(f"Clean rows: {len(df)} | Valid orders: {len(valid)}")
print(f"Revenue (valid orders): {valid['revenue_mad'].sum():,.0f} MAD")
print("\nRevenue by category:\n", valid.groupby("category")["revenue_mad"].sum().sort_values(ascending=False))
print("\nRevenue by city:\n", valid.groupby("city")["revenue_mad"].sum().sort_values(ascending=False))
print("\nStatus counts:\n", df["status"].value_counts())
