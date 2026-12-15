# python unit 4
# Introduction to Python Libraries
# jupyter notebook is used to run python code in browser

# claculate average
import pandas as pd  # pyright: ignore[reportMissingModuleSource]

df = pd.DataFrame(columns=["Python", "DSA", "ADBMS"])
df["Average"] = df[["Python", "DSA", "ADBMS"]].mean(axis=1)

# delete a column
df.drop(columns={"Average"},inplace=True)
print(df)

# file operations
import pandas as pd
df=pd.read_csv("sales.csv") # reads csv file
print(df)

# display the first five records from CSV
print(df.head())

# display the last five records from CSV
print(df.tail())

# check no of rows and columns
# o/p : (20(rows), 5(columns))
print(df.shape) 

# understand column data and not null values
print(df.info())

# statistical summary
# gives count, mean, min, standard deviation, max etc
print(df.describe())

# find unique values
# df.describe only returns numeric values 
# hence df.unique is use
print((df["Category"].unique()))

# cound the occurence of each category
print(df["Category"].value_counts())

# filter products based on price > 100
ex_prod=df[df["Price"]>100]
print(ex_prod)

# filter based on multiple conditions
result=df[
    (df["Category"]=="Electronics") & 
    (df["Price"] > 100)
    ]
print(result)

# sort by product price
sorted_df=df.sort_values(
    by="Price", # sorts by price
    ascending=False # sorts in descending order
)
print(sorted_df)

# sort of multiple columns
sorted_df=df.sort_values(
    by=["Category","Price"], # sorts by category and price
    ascending=[True,False] # sorts category in ascending order and price in descending order
)
print(sorted_df)

