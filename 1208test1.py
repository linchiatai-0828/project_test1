import pandas as pd

# 1. 讀取 CSV（請依實際下載的檔名調整）
df = pd.read_csv("Grocery_Inventory_and_Sales_Dataset.csv")

# 清理 Unit_Price（移除 '$' 或逗號後轉為數值；若原本就是數字也可安全轉換）
df["unit_price_clean"] = (
    df["Unit_Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["Stock_Quantity"] = pd.to_numeric(df["Stock_Quantity"], errors="coerce")
df["Sales_Volume"] = pd.to_numeric(df["Sales_Volume"], errors="coerce")

# 1. 計算每個商品的總庫存價值 = 庫存數量 * 單價
df["total_stock_value"] = df["Stock_Quantity"] * df["unit_price_clean"]
print("=== 1. 每個商品的總庫存價值（前 10 筆）===")
print(df[["Product_ID", "Product_Name", "Stock_Quantity", "unit_price_clean", "total_stock_value"]].head(10))

# 2. 找出最暢銷（依 Sales_Volume 銷售數量排序；若也想看銷售金額可另算 revenue）
df["revenue"] = df["Sales_Volume"] * df["unit_price_clean"]
top_by_volume = df.sort_values(by="Sales_Volume", ascending=False).head(5)
print("\n=== 2. 最暢銷商品（依銷售數量 Sales_Volume 前 5 名）===")
print(top_by_volume[["Product_ID", "Product_Name", "Sales_Volume", "revenue"]])

# 3. 計算 9 折後的收入
# 總收入 = 各商品 (銷售數量 * 單價) 加總，9 折後乘以 0.9
total_revenue = df["revenue"].sum()
discounted_revenue = total_revenue * 0.9

# 若題目是指「每個商品各自的 9 折後收入」，也可一併列出：
df["discounted_revenue"] = df["revenue"] * 0.9

print("\n=== 3. 9 折後的收入 ===")
print(f"原始總收入：{total_revenue:.2f}")
print(f"9 折後總收入：{discounted_revenue:.2f}")
print(df[["Product_ID", "Product_Name", "revenue", "discounted_revenue"]].head(10))