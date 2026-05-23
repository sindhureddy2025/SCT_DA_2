import pandas as pd

# Load dataset
df = pd.read_csv("superstore.csv")

# Display first 5 rows
print("Original Dataset:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing numeric values with 0
numeric_cols = df.select_dtypes(include='number').columns
df[numeric_cols] = df[numeric_cols].fillna(0)

# Fill missing text values with 'Unknown'
text_cols = df.select_dtypes(include='object').columns
df[text_cols] = df[text_cols].fillna("Unknown")

# Convert Order Date column to datetime
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'])

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print(df.head())