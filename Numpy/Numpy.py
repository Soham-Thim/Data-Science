#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install numpy pandas openpyxl matplotlib


# In[3]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
print(np.__version__)
print(pd.__version__)


# In[5]:


import numpy as np
numbers = np.array([10,20,30,40,50,60])
print(numbers)
print(type(numbers))


# In[18]:


data = np.array ([
    [12,15,18],
    [14,19,15]
])
print(data)


# In[19]:


print(np.zeros(5))
print(np.ones(6))
print(np.arange(1,11))
print(np.linspace(1,10,5))
print(np.full(5,7))
print(np.eye(5))


# In[21]:


import numpy as np
numbers = np.array([10,20,30,40,50,60])
print(numbers[0])
print(numbers[3])
print(numbers[5])


# In[24]:


print(numbers[1:3])
print(numbers[:4])
print(numbers[3:])
print(numbers[::3])


# In[27]:


data = np.array([
    [40,50,60],
    [90,50,30]
])
print(data)
print(data[0,2])
print(data[1,1])


# In[28]:


import numpy as np

a = np.array([10, 20, 30])
b = np.array([5, 10, 15])

print(a + b)
print(a - b)
print(a * b)
print(a / b)


# In[30]:


total = np.array([55,66,44,88,99,77])
print("Total mean : ",np.mean(total))
print("Median is :", np.median(total))
print("Standard Deviation is ", np.std(total))


# In[33]:


num = np.array([10,20,30,40,50,60])
new = num.reshape(2,3)
print(new)


# In[ ]:




