# 16/12/26
# combining datasets
# concat and merge

# concatenating dataframes

group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})
group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,95]
})
combined=pd.concat(
    [group1,group2],
    ignore_index=True
)
print(combined)

# merging two dataframes
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})
marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "NTI":[74,65,70]
})
result=pd.merge(
    student,
    marks,
    on="Rno" # merge both DataFrames using the common column Rno
)
print(result)

# inner join
# Returns only matching records from both DataFrames
r1=pd.merge(student,marks,on="Rno",how="inner")
print(r1)

# left join
# Returns all records from the left DataFrame and matching records from the right DataFrame
r2=pd.merge(student,marks,on="Rno",how="left")
print(r2)

# outer join
# Returns all records from both DataFrames, whether matching or not
r3=pd.merge(student,marks,on="Rno",how="outer")
print(r3)
