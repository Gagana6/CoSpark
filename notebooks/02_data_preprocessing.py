
import pandas as pd
import re
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR / "data" / "raw"
    / "customer_support_tickets.csv"
    / "customer_support_tickets.csv"
)

OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Original dataset:", df.shape)

# 1. Remove personally identifiable information
PII_COLUMNS = [
    "Customer Name",
    "Customer Email",
    "Customer Age",
    "Customer Gender"
]

df = df.drop(columns=PII_COLUMNS)

# 2. Replace missing text values
text_columns = ["Ticket Subject", "Ticket Description"]

for col in text_columns:
    df[col] = df[col].fillna("")

# 3. Replace product placeholder with actual product
df["Ticket Description"] = df.apply(
    lambda row: row["Ticket Description"].replace(
        "{product_purchased}",
        str(row["Product Purchased"])
    ),
    axis=1
)

# 4. Redact email addresses
def redact_pii(text):
    text = str(text)

    # Email addresses
    text = re.sub(
        r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL]',
        text
    )

    # Phone numbers (basic pattern)
    text = re.sub(
        r'\b(?:\+?\d[\d\s().-]{7,}\d)\b',
        '[PHONE]',
        text
    )

    # ZIP/postal codes (basic five-digit pattern)
    text = re.sub(
        r'\b\d{5}(?:-\d{4})?\b',
        '[POSTAL_CODE]',
        text
    )

    return text

df["Ticket Description"] = (
    df["Ticket Description"].apply(redact_pii)
)

# 5. Remove unnecessary whitespace
df["Ticket Subject"] = df["Ticket Subject"].str.strip()
df["Ticket Description"] = df["Ticket Description"].str.strip()

# 6. Remove unreliable resolution text
df = df.drop(columns=["Resolution"])

# 7. Save cleaned dataset
output_path = OUTPUT_DIR / "cleaned_tickets.csv"
df.to_csv(output_path, index=False)

print("\n========== PREPROCESSING COMPLETE ==========")
print("Cleaned dataset shape:", df.shape)
print("Remaining columns:", df.columns.tolist())
print("Missing values:\n", df.isnull().sum())
print("\nSaved to:", output_path)