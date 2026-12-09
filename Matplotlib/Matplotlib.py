#!/usr/bin/env python
# coding: utf-8

# In[2]:


import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [10,20,30,40,50]
plt.plot(x,y)
plt.show()


# In[4]:


months = ["jan","feb","march","apr","may"]
sales = [10000, 15000, 12000, 20000, 25000]

plt.plot(months,sales)
plt.title("Monthly sales Report")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()
plt.plot(
    months,
    sales,
    color="blue",
    marker="o",
    linestyle="--",
    linewidth=2,
    markersize=8
)

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)

plt.show()


# In[6]:


Students = ["a","b","c","d","e"]
Marks = [75,85,95,65,91]

plt.bar(Students,Marks)

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# In[8]:


plt.barh(Students,Marks)

plt.title("Student Marks")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()


# In[9]:


hours = [1,2,3,4,5,6,7]
marks = [75,67,84,75,83,62,38]

plt.scatter(hours,marks)

plt.title("Study Hours vs Marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.show()


# In[15]:


marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 90, 95]

plt.hist(marks, bins=7, edgecolor="orange")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.show()


# In[18]:


act = ["P","A","L"]
val = [70,20,10]
plt.pie(
    val,
    labels=act,
    autopct="%1.1f%%"
)
plt.title("Student Attendence")
plt.show()
plt.pie(
    val,
    labels=act,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.1, 0, 0),
    shadow=True
)

plt.show()


# In[19]:


marks = [40, 45, 50, 55, 60, 65, 70, 75, 80, 150]
plt.boxplot(marks)
plt.title("Students Marks Box Pllot")
plt.ylabel("Marks")
plt.show()


# In[22]:


students = ["A","B","C","D"]
marks = [70,80,60,90]
hours = [2,3,1,5]

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.bar(students,marks)
plt.title("Students Marks")

plt.subplot(1, 2, 2)
plt.plot(students, hours, marker="o")
plt.title("Study Hours")

plt.tight_layout()
plt.show()


# In[2]:


import matplotlib.pyplot as plt

x=[1,2,3,4,5]

y1=[10,20,30,40,50]
y2=[15,25,35,45,55]

plt.plot(x, y1,label="2025",marker="o")
plt.plot(x, y2,label="2026",marker="s")

plt.title("Yeraly Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()
plt.grid(True)

plt.show()


# In[3]:


# Matplotlib with NumPy
import numpy as np 
import matplotlib.pyplot as plt

x = np.array([1,2,3,4,5])
y = np.array([10,20,30,40,50])

plt.plot(x, y)

plt.title("Numpy and matplotlib")
plt.show()


# In[4]:


x = np.linspace(0,10,100)
y = x ** 2

plt.plot(x,y)

plt.title("Square of Function")
plt.xlabel("X")
plt.ylabel("X Square")

plt.show()


# In[7]:


import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student" : ["Amit","Rahul","Jay","Raj"],
    "Marks": [70,89,94,67]
}
df = pd.DataFrame(data)
plt.bar(df["Student"],df["Marks"])

plt.title("Student Performance")
plt.xlabel("Student")
plt.ylabel("Marks")

plt.show()


# In[ ]:




