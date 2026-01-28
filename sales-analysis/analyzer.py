import os

print("current directory:", os.getcwd())

data_path = "data/sales.csv"
if os.path.exists(data_path):
    print(f"Found {data_path}")
else:
    print(f"cannot find {data_path}")
    print("Make sure your running from the sales-analysis folder!")


# working with files
import pandas as pd
import json 

# reading csv file
df = pd.read_csv("data/sales.csv")
print("CSV DATA")
print(df)
print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")

# quick operations:: calculate total for each row
df['total'] = df['quantity'] * df['price']
print("\nwith totals")
print(df)

# we use pandas as excel 
# create output dir
os.makedirs('output', exist_ok=True)

# saving data in differnt formates
# json
df.to_json('output/sales_data.json', orient='records', indent=2)

# excel
df.to_excel('output/sales_with_totals.xlsx', index= False)
 
