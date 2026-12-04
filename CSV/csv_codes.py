#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
df = pd.read_csv("data1.csv")
print(df)


# In[4]:


print("First 7 rows:")
print(df.head(7))


# In[5]:


print("Shape")
print(df.shape)


# In[6]:


print("Columns")
print(df.columns)


# In[7]:


print("Information")
df.info()


# In[9]:


print("Statistical Summary : ")
print(df.describe())


# In[10]:


print(df.isnull().sum())


# In[12]:


df["Age"] = df["Age"].fillna(df["Age"].median())
print(df)


# In[14]:


df["Total_Score"] = df["Total_Score"].fillna(df["Total_Score"].mean())
print(df)


# In[16]:


df = df.drop_duplicates()
print(df)


# In[17]:


df["Student_Name"] = df["Student_Name"].str.strip()

df["City"] = df["City"].str.strip()

print(df)


# In[19]:


top_students = df[df["Total_Score"] > 80]

print(top_students)


# In[21]:


sorted_students = df.sort_values(
    by="Total_Score",
    ascending=False
)

print(sorted_students)


# In[22]:


city_analysis = df.groupby("City")["Practical_Marks"].mean()

print(city_analysis)


# In[26]:


print("Average Marks:", np.mean(df["Assignment_Score"]))

print("Median Marks:", np.median(df["Total_Score"]))

print("Standard Deviation:", np.std(df["Internal_Marks"]))


# In[27]:


df.to_csv("cleaned_student_data.csv", index=False)

print("Cleaned dataset saved successfully!")

