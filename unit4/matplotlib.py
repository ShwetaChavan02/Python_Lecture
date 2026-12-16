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