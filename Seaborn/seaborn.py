#!/usr/bin/env python
# coding: utf-8

# In[9]:


import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

data = {
    "Month":[1,2,3,4,5],
    "Sales":[100,180,150,267,365]
}
df = pd.DataFrame(data)
sns.lineplot(data=df, x="Month", y="Sales")

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.show()


# In[8]:


# Dataset	 Description

# tips	     Restaurant bills and tips
# iris	     Flower measurements
# titanic	 Passenger information
# penguins	 Penguin measurements
# flights	 Monthly airline passengers
# diamonds	 Diamond prices and features
# planets	 Exoplanet discoveries
# mpg	     Automobile fuel efficiency


# In[10]:


df = sns.load_dataset("tips")
print(df.head())       # First 5 rows
print(df.tail())       # Last 5 rows
print(df.shape)        # Rows and columns
print(df.columns)      # Column names
print(df.info())       # Data types
print(df.describe())   # Statistical summary
print(df.isnull().sum())  # Missing values


# In[14]:


df = sns.load_dataset("tips")

sns.scatterplot(
    data = df,
    x = "total_bill",
    y = "tip"
)

plt.title("Total Bill vs tips")
plt.show()


# In[16]:


df = sns.load_dataset("tips")

sns.scatterplot(
    data = df,
    x = "total_bill",
    y = "tip",
    hue = "sex"
)

plt.title("Total Bill vs tips")
plt.show()


# In[21]:


flights = sns.load_dataset("flights")
sns.lineplot(
    data = flights,
    x = "year",
    y = "passengers"
)
plt.title("Yearly Passanger Trend")
plt.show()
sns.histplot(
    data = df,
    x = "total_bill",
    bins = 20,
    color="skyblue",
    kde = True
)

plt.title("Dstribution of Total bills")
plt.show()


# In[22]:


sns.kdeplot(
    data=df,
    x="total_bill",
    fill=True
)

plt.title("KDE Distribution")
plt.show()


# In[23]:


sns.ecdfplot(
    data=df,
    x="total_bill"
)

plt.title("ECDF Plot")
plt.show()


# In[24]:


sns.barplot(
    data = df,
    x = "day",
    y = "total_bill"
)
plt.title("Average Bill by Day")
plt.show()


# In[25]:


sns.countplot(
    data=df,
    x="day"
)
plt.title("Numbers  of Customers by Day")
plt.show()


# In[27]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill"
)

plt.title("Bill Distribution by Day")
plt.show()


# In[28]:


sns.violinplot(
    data=df,
    x = "day",
    y = "total_bill"
)
plt.title("Violin plot of Bills")
plt.show()


# In[29]:


sns.stripplot(
    data=df,
    x="day",
    y="total_bill",
    jitter=True
)

plt.title("Individual Bills by Day")
plt.show()


# In[31]:


sns.swarmplot(
    data=df,
    x="day",
    y="total_bill"
)
plt.title("swarm plot")
plt.show()


# In[3]:


import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")
corr = df.select_dtypes(include="number").corr()
sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)
plt.title("correlation heatmap")
plt.show()


# In[4]:


df = sns.load_dataset("iris")

sns.pairplot(
    df, hue="species"
)
plt.show()


# In[6]:


sns.jointplot(
    data=df,
    x="sepal_length",
    y="petal_length",
    kind="scatter"
)
plt.show()


# In[7]:


df =  sns.load_dataset("tips")

sns.regplot(
    data=df,
    x="total_bill",
    y="tip"
)
plt.title("Regression Analysis")
plt.show()


# In[9]:


sns.lmplot(
    data = df,
    x = "total_bill",
    y = "tip",
    hue = "sex"
)
plt.show()


# In[10]:


# Style	          Appearance
# darkgrid	      Dark grid background
# whitegrid	      White background with grid
# dark	          Dark background
# white	          Plain white background
# ticks	          White background with axis ticks


# In[13]:


sns.set_theme(style="dark")
sns.histplot(data=df,x="total_bill",kde=True)
plt.show()


# In[14]:


# sns.set_palette("deep")
# sns.set_palette("pastel")
# sns.set_palette("muted")
# sns.set_palette("bright")
# sns.set_palette("colorblind")
# # sns.set_palette("viridis")


# In[18]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill",
    palette="colorblind",
    hue="day",
    legend=False
)

plt.show()


# In[20]:


plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip"
)
plt.xticks(rotation=45)
plt.show()


# In[22]:


df = sns.load_dataset("tips")
g = sns.FacetGrid(df, col="time")
g.map_dataframe(
    sns.histplot,
    x = "total_bill"
)
plt.show()


# In[23]:


sns.relplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="sex",
    col="time",
    kind="scatter"
)
plt.show()


# In[24]:


sns.displot(
    data=df,
    x="total_bill",
    hue="sex",
    kind="hist",
    kde=True
)
plt.show()


# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[3]:


df = sns.load_dataset("tips")


# In[4]:


print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())


# In[5]:


sns.heatmap(
    df.isnull(),
    cbar=False,
    cmap="viridis"
)
plt.title("missing values")
plt.show()


# In[6]:


sns.histplot(
    data = df,
    x ="total_bill",
    kde=True
)
plt.title("Total Bill Distribution")
plt.show()


# In[7]:


sns.barplot(
    data=df,
    x="sex",
    y="tip"
)

plt.title("Average Tips by Gender")
plt.show()


# In[8]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill"
)

plt.title("Bills by Day")
plt.show()


# In[9]:


numeric_df = df.select_dtypes(include="number")

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Feature Correlation")
plt.show()


# In[10]:


sns.pairplot(
    df,
    hue="sex"
)

plt.show()


# In[ ]:




