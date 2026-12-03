#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
marks = pd.Series([65,84,37,91])
print(marks)


# In[4]:


data = {
    "Name" : ["a","b","c","d","e"],
    "Age" : [20,22,23,25,24],
    "Marks" : [89,85,75,65,94]
}
df = pd.DataFrame(data)
print(df)


# In[6]:


df =  pd.read_csv("Data.csv")
print(df)


# In[7]:


df.head()


# In[9]:


df.tail()


# In[12]:


df.shape


# In[13]:


df.columns


# In[16]:


df.info()


# In[17]:


df.describe()


# In[18]:


df.dtypes


# In[21]:


import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Jay"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 78, 88, 65],
    "City": ["Vadodara", "Ahmedabad", "Surat", "Vadodara", "Surat"]
}

df = pd.DataFrame(data)


# In[22]:


result = df[df["Marks"]>80]
print(result)


# In[24]:


result = df[df["City"] == "Vadodara"]
print(result)


# In[26]:


result = df[
    (df["Marks"] > 80) &
    (df["Age"] > 20)
]

print(result)


# In[29]:


result = df.sort_values(by="Marks")
print(result)


# In[31]:


result = df.sort_values(by="Marks", ascending=False)

print(result)


# In[33]:


result = df.sort_values(
    by=["City", "Marks"],
    ascending=[True, False]
)

print(result)


# In[34]:


import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Jay"],
    "City": ["Vadodara", "Surat", "Vadodara", "Surat", "Vadodara"],
    "Marks": [85, 90, 78, 88, 65]
}

df = pd.DataFrame(data)


# In[35]:


result = df.groupby("City")["Marks"].mean()
print(result)


# In[37]:


result = df.groupby("City")["Marks"].sum()
print(result)


# In[39]:


result = df.groupby("City")["Name"].count()
print(result)


# In[41]:


result = df.groupby("City")["Marks"].agg(
    ["mean","max","min","count"]
)
print(result)


# In[ ]:




