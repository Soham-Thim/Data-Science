#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[4]:


df = pd.read_csv("data1.csv")
print(df)


# In[7]:


df.sample(5)


# In[8]:


df.describe()


# In[10]:


print(df.isnull().sum().sum())


# In[11]:


df["Gender"] = df["Gender"].fillna(
    df["Gender"].mode()[0]
)
print(df)


# In[13]:


df["Total_Score"] = pd.to_numeric(
    df["Total_Score"],
    errors="coerce"
)
print(df)


# In[15]:


print(df[df["Total_Score"].isna()])


# In[16]:


print("Mean:")
print(df.select_dtypes(include="number").mean())

print("Median:")
print(df.select_dtypes(include="number").median())

print("Mode:")
print(df.mode().iloc[0])

print("Variance:")
print(df.select_dtypes(include="number").var())

print("Standard Deviation:")
print(df.select_dtypes(include="number").std())


# In[17]:


print(df.groupby("Gender")["Total_Score"].mean())


# In[18]:


print(df.groupby("City")["Student_ID"].count())


# In[19]:


print(df.groupby("City")["Total_Score"].max())


# In[ ]:




