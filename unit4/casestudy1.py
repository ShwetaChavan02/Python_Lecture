# 18/12/26
# case studies in numpy, pandas and matplotlib

# Install seaborn from a terminal with: python -m pip install seaborn
# import required libraries
import seaborn as sns  # type: ignore[reportMissingModuleSource]
import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]

# load the tips dataset
tips=sns.load_dataset('tips')

# gives number of columns
tips.head() 

# 1. Extract total_bill and tip as numpy arrays
total_bill_np=tips['total_bill'].to_numpy() # .to_numpy() is used to convert dataframe into  numpy array
tip_np=tips['tip'].to_numpy()
print("Total Bill :",total_bill_np[:10])
print("Tip",tip_np)

# 2. Detect missing values in tip and total bill
missing_total_bill=tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()
print("Missing total_bill values :",missing_total_bill)
print("Missing tip values :",missing_tip)

# 3. Fill missing tip with median
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)
print("Median tip :",median_tip)
print("Missing tip values after filling :\n",tips['tip'].isna())

# 4. Rank customers by tip percenatge
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)
print("Top 5 ranked customers tip tip percentage:\n")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

# 5. Scatter plot : total bill vs tip
plt.figure(figsize=(8, 6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Total bill($)')
plt.ylabel('Tip($)')
plt.title('Scatter plot : Total Bill vs Tip')
plt.grid(True)
plt.show()

