#!/usr/bin/env python
# coding: utf-8

# In[7]:


# Mean 
import numpy as np 
marks = [50, 60, 80, 90]
mean = np.mean(marks)
print(mean)


# In[8]:


# Median
median = np.median(marks)
print(median)


# In[3]:


# Mode
from scipy import stats
marks = [50, 60, 60, 70, 80, 60, 90]
mode = stats.mode(marks,keepdims=False)
print("Mode is :",mode.mode)


# In[1]:


get_ipython().system('pip install scipy')


# In[9]:


import numpy as np
from scipy import stats
marks = [55,72,94,87,95,86,49,73,61,52,46]
print("Mean is :",np.mean(marks))
print("Median is :",np.median(marks))
print("Mode is :",stats.mode(marks, keepdims=False).mode)


# In[10]:


# Variance
import numpy as np
marks = [66,99,88,77,22,55,44,33]
variance = np.var(marks)
print("Variance:", variance)


# In[11]:


# Standard Variance 
std = np.std(marks)
print("Standard Deviation:", std)


# In[15]:


# correlation
import pandas as pd
data = {
    "Hours" : [1,2,3,4,5],
    "Marks" : [86,94,82,71,81]
}
df = pd.DataFrame(data)
correlation = df["Hours"].corr(df["Marks"])
print("correlation : ",correlation)


# In[17]:


# Covariance
print("Covariance",df.cov())


# In[19]:


# Probability Basics

favourable = 1
total = 2

probability = favourable / total

print("Probability:", probability)


# In[21]:


dice = [1,2,3,4,5,6]
F = 3
t = len(dice)
print(F/t)


# In[22]:


# outliers

import pandas as pd

data = [50, 55, 60, 65, 70, 75, 200]

Q1 = pd.Series(data).quantile(0.25)
Q3 = pd.Series(data).quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = [
    x for x in data
    if x < lower or x > upper
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Outliers:", outliers)


# In[ ]:




