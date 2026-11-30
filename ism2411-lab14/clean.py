# Missing data was also unclear. Although initially the average for quantity sold was 11.4, after taking out the 9,999 blank entries themean became around 5.0. The 94 missing quantities were therefore
# replaced with double the average order size. Prior to analysing real data I would wish to investigate the reasons for the missing data and
# see if using the median would have been a better method of imputing data.

# Yes. As well as outlining the coding, each note also describes reasoning
# behind it. why rows without an order id have been deleted as
# sales cannot be recognised without one.

# I had not anticipated that there would be negative prices and
# revenues. I had presumed that each row represented a sale. In fact,
# they were for goods being returned and so, revenue must be adjusted to
# reflect refunds to customers.


import os

import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Exercise 1 - Inspect
print("=== Exercise 1: Inspect ===")
df = pd.read_csv('data/messy_sales.csv')
df.info()
print(df.isnull().sum())
print()

# Exercise 2 - Standardize column names
print("=== Exercise 2: Standardize column names ===")
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.tolist())
print()


# Exercise 3 - Handle missing values
print("=== Exercise 3: Handle missing values ===")
print("Shape before:", df.shape)


df = df.dropna(subset=['order_id', 'order_date'])

for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].mean())

print("Shape after:", df.shape)
print(df.isnull().sum())
print()


# Exercise 4 - Fix types
print("=== Exercise 4: Fix types ===")
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("Dates that became NaT:", df['order_date'].isna().sum())

df['unit_price'] = (
    df['unit_price']
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)
df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())

df['quantity_sold'] = df['quantity_sold'].round().astype(int)

df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)
print()


# Exercise 5 - Check duplicates
print("=== Exercise 5: Check duplicates ===")
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)
print()


# Exercise 6 - Describe
print("=== Exercise 6: Describe ===")
print(df.describe())
print()

print("Rows with quantity_sold == 9999:", (df['quantity_sold'] == 9999).sum())
df = df[df['quantity_sold'] != 9999]
print("Shape after dropping placeholders:", df.shape)
print()


# Exercise 7 - Save
print("=== Exercise 7: Save ===")
df.to_csv('data/clean_sales.csv', index=False)

reloaded = pd.read_csv('data/clean_sales.csv')
reloaded.info()

reloaded = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
reloaded.info()
