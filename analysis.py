"""Supermarket sales analysis - simple project for GitHub practice."""
import pandas as pd

df = pd.read_csv("supermarket_sales.csv", parse_dates=["Date"])

print("Total sales:", df["Sales"].sum())
print("Average order value:", round(df["Sales"].mean(), 2))

print("\nSales by branch:")
print(df.groupby("Branch")["Sales"].sum().sort_values(ascending=False))

print("\nSales by category:")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

print("\nSales by payment method:")
print(df.groupby("Payment")["Sales"].sum())

df["Month"] = df["Date"].dt.to_period("M")
print("\nMonthly sales:")
print(df.groupby("Month")["Sales"].sum())
