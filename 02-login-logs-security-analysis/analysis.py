"""Clean login logs and flag brute-force patterns. Run: python analysis.py"""
import pandas as pd

df = pd.read_csv("data/login_logs_messy.csv")
print(f"Raw rows: {len(df)}")
df = df.drop_duplicates()
df["timestamp"] = pd.to_datetime(df["timestamp"], dayfirst=True, format="mixed")
df["status"] = df["status"].str.strip().str.lower()
df["country"] = df["country"].str.strip().str.title()
df["hour"] = df["timestamp"].dt.hour
df = df.sort_values("timestamp")
df.to_csv("data/login_logs_cleaned.csv", index=False)

failed = df[df["status"] == "failed"]
print(f"Clean rows: {len(df)} | Failed logins: {len(failed)} ({len(failed)/len(df)*100:.1f}%)")
suspicious = (failed.groupby(["ip_address", "username", "country"]).size()
              .reset_index(name="failed_attempts")
              .query("failed_attempts >= 20")
              .sort_values("failed_attempts", ascending=False))
suspicious.to_csv("suspicious_ips.csv", index=False)
print("\nSuspicious IPs (>=20 failed attempts):\n", suspicious)
print("\nFailed logins by hour:\n", failed.groupby("hour").size())
print("\nMost targeted users:\n", failed["username"].value_counts().head(10))
