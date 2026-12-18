# 18/12/26
# Case study 2 : numpy, pandas, matplotlib

# import libraries
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# load dataset
crashes = sns.load_dataset("car_crashes")
crashes.head()

# 1. Create a numpy array of total_crashes from the dataset
total_np = np.asarray(crashes["total"])
print("NumPy array of total crashes (first 5 values) :")
print(total_np[:5])

# 2. Create a series fo alcohol related crashes
alcohol_series=pd.Series(crashes["alcohol"])
print("Alcohol series(first 5 values):")
print(alcohol_series.head())

# 3. Check for missing values and fill missing entries in not_distracted using the column mean
missing_not_distracted=crashes["not_distracted"].isna().sum()
mean_not_distracted=crashes["not_distracted"].mean()
crashes["not_distracted"]=crashes["not_distracted"].fillna(mean_not_distracted)
print("Missing values in 'not_distracted':",missing_not_distracted)
print("Filled missing values with mean:",mean_not_distracted)

# 4. Select all rows where speeding rate is greater than median
median_speeding=crashes["speeding"].median()
high_speeding=crashes[crashes["speeding"] > median_speeding]
print("Rows where speeding > median (first 5 rows):")
print(high_speeding.head())

# 5. Plot a scatter plot of alcohol vs speeding
plt.figure(figsize=(8, 6))
plt.scatter(crashes['alcohol'],crashes['speeding'])
plt.xlabel('Alcohol related crashes($)')
plt.ylabel('Speeding rate($)')
plt.title('Scatter plot : Alcohol vs Speeding')
plt.grid(True)
plt.show()


# Extra question : Bar chart 
plt.bar( crashes['alcohol'],crashes['speeding'],
    color=["red", "yellow"]
)
plt.title("Alcohol vs Speeding")
plt.xlabel("Alcohol related crashes")
plt.ylabel("Speeding rates")
plt.ylim(0,100)
plt.grid(False)
plt.show()

