# python unit 4
# Introduction to Python Libraries
# jupyter notebook is used to run python code in browser# file operations

# handeling missing values adn duplicate data
import pandas as pd  # pyright: ignore[reportMissingModuleSource]
data={
    "Name":["Rohan","Harshita","Tanay","Chitra","Chitra"],
    "Marks":[78,65,None,85,85],
    "Attendance":[72,56,42,None,None]
}
df=pd.DataFrame(data)
print(df)

# identify missing values are present in the dataframe or not
# is no null value present: false
# if null value present : true
print(df.isnull())

# count the missing values column wise
print(df.isnull().sum())

#remove reocrds containing missing values in the dataframe
clean_df=df.dropna()
print(clean_df)

# handle missing values without removing them from the dataframe
# fills up the missing value by mean or median or mode value of the dataframe
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print(df)

# handle duplicate values in the dataframe
# duplicate values is presented by true
print(df.duplicated())

# remove duplicate values
# the second occurring data is deleted as it is the duplicate
df=df.drop_duplicates()
print(df)

# data transformation
import pandas as pd
df=pd.read_csv("Sales.csv")
print(df)

# caclulate revenue for each order
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

# create new column product_category based on pricing conditions
df["Price_Category"]=df["Price"].apply(
    lambda x:"Premium" if x > 100 # conditioning 
    else "Medium" if x >= 30
    else "Budget"
)
print(df[["Product","Price","Price_Category"]])

# calculate discount and discounted price
# 10% discount on all products
df["Discount"]=df["Price"] * 0.10
df["Discounted_Price"]=df["Price"] - df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Discounted_Price"
]])

# apply category specific discount 
# electronics 10%
# furniture 15%
# office supplies 15%
# stationary 8%
discount={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Discount"]=df["Category"].map(discount)
df["Discounted_Price"]=(df["Price"] * (1-df["Discount"]))
print(df[[
    "Product",
    "Price",
    "Discount",
    "Discounted_Price"
]])

# grouping and aggregation
# calculate the revenue based on category
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

# calculate total quantity sold category
category_qty=df.groupby("Category")["Quantity"].sum()
print(category_qty)

# Calculate multiple aggregate values

category_report = df.groupby("Category").agg(
    total_order=("OrderID", "count"),
    total_quantity=("Quantity", "sum"),
    total_revenue=("Revenue", "sum"),
    avg_order_revenue=("Price", "mean")
)
print(category_report.round(2))

# overall sales summary
print("Total Revenue: ",df["Revenue"].sum())
print("Total Quantity Sold: ",df["Quantity"].sum())
print("Average Revenue per order: ",df["Revenue"].mean())
print("Highest Order Revenue: ",df["Revenue"].max())
print("Lowest Order Revenue: ",df["Revenue"].min())
print("Total Orders: ",df["OrderID"].count())


