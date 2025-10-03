import pandas as pd

# 读取Excel文件
df = pd.read_excel('本地销售数据.xlsx')

# 显示基本信息
print("Excel文件基本信息：")
print(f"总行数: {len(df)}")
print(f"列名: {list(df.columns)}")
print("\n前5行数据:")
print(df.head())

# 显示各列数据类型
print("\n各列数据类型:")
print(df.dtypes)

# 如果有数值列，显示统计信息
numeric_columns = df.select_dtypes(include=['number']).columns
if len(numeric_columns) > 0:
    print("\n数值列统计信息:")
    print(df[numeric_columns].describe())