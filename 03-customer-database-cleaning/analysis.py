"""Clean a messy customer database. Run: python analysis.py"""
import pandas as pd, re

df = pd.read_csv("data/customers_messy.csv", dtype=str).fillna("")
print(f"Raw rows: {len(df)}")
df = df.drop_duplicates(subset="customer_id")
df["full_name"] = df["full_name"].str.strip().str.title()
df["email"] = df["email"].str.strip().str.lower()
df["email_valid"] = df["email"].str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
df.loc[~df["email_valid"], "email"] = ""
def clean_phone(p):
    digits = re.sub(r"\D", "", p)
    if digits.startswith("00212"): digits = "0" + digits[5:]
    elif digits.startswith("212"): digits = "0" + digits[3:]
    return digits if len(digits) == 10 and digits.startswith("0") else ""
df["phone"] = df["phone"].apply(clean_phone)
df["city"] = df["city"].str.strip().str.title()
df["signup_date"] = pd.to_datetime(df["signup_date"], dayfirst=True, format="mixed")
df["total_orders"] = pd.to_numeric(df["total_orders"], errors="coerce").fillna(0).astype(int)
df["total_spent_mad"] = (df["total_spent_mad"].str.replace("MAD","",regex=False)
    .str.replace(" ","",regex=False).astype(float))
df = df.sort_values("signup_date")
df.to_csv("data/customers_cleaned.csv", index=False)
print(f"Clean rows: {len(df)}")
print(f"Valid emails: {(df['email']!='').sum()} | Valid phones: {(df['phone']!='').sum()}")
print("\nCustomers by city:\n", df["city"].value_counts())
print("\nTop customers by spending:\n", df.nlargest(5,"total_spent_mad")[["full_name","city","total_spent_mad"]])
