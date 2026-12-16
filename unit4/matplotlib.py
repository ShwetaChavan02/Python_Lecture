# data visualization
pip install matplotlib
# data visualization
import numpy as np
import matplotlib.pyplot as plt

# student names 
students=np.array(["Charu","Bharat","Swara","Ashish"])
#marks
marks=np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])
subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)
#calculate subject wise marks
sub_avg=marks.mean(axis=0)
#calculate student wise marks
std_avg=marks.mean(axis=1)
print("Subject wise marks : ",sub_avg)
print("Students wise marks : ",std_avg)

# line graph
plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
    linestyle="-",
    linewidth=1,
    markersize=8
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()

#  bar chart
plt.bar(
    subjects,
    sub_avg,
    color=["blue", "green", "red", "yellow"]
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.ylim(0,100)
plt.grid(False)
plt.show()


# multiple line plots graphs
plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="d",label="Ashish")
plt.plot(subjects,marks[4],marker="*",label="Rohan")
plt.title("Subject wise Student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend()
plt.grid("Marks")
plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()

plt.grid(True)
plt.ylim(0,100)
plt.show()

# scatter plot graph
study_hours=np.array([1,2,3,4,5,6,7])
student_marks=np.array([40,78,56,85,60,96,74])
plt.scatter(study_hours,student_marks,color="green")
plt.title("Study hours vs Marks")
plt.xlabel("Study Hourse")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# histogram
# flaten() converts a multi-dimensional array to a one-dimensional array
all_marks=marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

import pandas as pd
import matplotlib.pyplot as plt
# reads sales dataset
df=pd.read_csv("sales.csv")
print(df.head())
# create revenue colum
df["Revenue"]=df["Quantity"] * df["Price"]
print(df)

# pie chart
category_quantity=df.groupby("Category")["Quantity"].sum()
plt.pie(
    category_quantity,
    labels=category_quantity.index,
    autopct="%1.11f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()

# scatter plot
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="darkblue",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# line plot
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="blue",
    marker="*"
)
plt.title("Revenue across Orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# category summary
category_summary=df.groupby("Category").agg(
    Total_Orders=("OrderID","count"),
    Total_Quantity=("Quantity","sum"),
    Total_Revenue=("Revenue","sum"),
    Average_Revenue=("Revenue","mean"),
    Average_Price=("Price","mean")
)
print(category_summary)

# comapre category wise quantity and revenue
category_summary[["Total_Quantity","Total_Revenue"]].plot(
    kind="bar",
    subplots=True,
    layout=(1,2),
    figsize=(12,5),
    legend=False
)
plt.tight_layout()
plt.show()

# top five products by revenue
product_revenue=(
    df.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(product_revenue)
product_revenue.plot(
    kind="barh",
    color="teal",
    edgecolor="black"
)
plt.title("Top 5 products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Products")
plt.tight_layout()
plt.show()



