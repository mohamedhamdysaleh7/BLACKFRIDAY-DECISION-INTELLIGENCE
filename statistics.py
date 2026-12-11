import pandas as pd
df = pd.read_csv('retail_black_friday_sales_100k.csv')

#فحص البيانات من اي تكرار او قيم مفقوده (data Quality check)
print("--- 1. Data Health Check ---")
print("Total Rows:", len(df))
print("Duplicate Transactions:", df['transaction_id'].duplicated().sum())
print("Missing Values:\n", df.isnull().sum()[df.isnull().sum() > 0])

# بتشيل اي duplicates (data cleaning)
df = df.drop_duplicates(subset=['transaction_id']).dropna(subset=['product_category', 'original_price', 'discount_pct'])
df['product_category'] = df['product_category'].str.strip()

# بيعمل شيك علي الخصم حسب وجود عمود الكميه ولا لا 
if 'quantity' in df.columns:
    df['net_revenue'] = df['original_price'] * (1 - df['discount_pct'] / 100) * df['quantity']
else:
    df['net_revenue'] = df['original_price'] * (1 - df['discount_pct'] / 100)

# Statistics بتاعت كل category
print("\n--- 2. Category Statistics (Mean & Std) ---")
summary = df.groupby('product_category').agg(
    Total_Orders=('transaction_id', 'count'),
    Mean_Revenue=('net_revenue', 'mean'),
    Std_Revenue=('net_revenue', 'std'),
    Avg_Discount_Pct=('discount_pct', 'mean')
).round(2)

print(summary)