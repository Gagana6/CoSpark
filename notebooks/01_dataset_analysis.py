
import pandas as pd
from pathlib import Path

# Dataset path
DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "customer_support_tickets.csv"
    / "customer_support_tickets.csv"
)

# Load dataset
df = pd.read_csv(DATA_PATH)

# 1. Dataset overview
print("\n========== DATASET OVERVIEW ==========")
print("Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# 2. Data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# 3. Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 4. Ticket type distribution
print("\n========== TICKET TYPES ==========")
print(df["Ticket Type"].value_counts())

# 5. Priority distribution
print("\n========== PRIORITY DISTRIBUTION ==========")
print(df["Ticket Priority"].value_counts())

# 6. Ticket status
print("\n========== TICKET STATUS ==========")
print(df["Ticket Status"].value_counts())

# 7. Duplicate records
print("\nDuplicate Rows:", df.duplicated().sum())