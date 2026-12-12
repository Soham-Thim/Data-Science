#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd

import sklearn
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score


# In[2]:


# Dataset	                Purpose

# Iris	                    Flower classification
# Diabetes	                Regression
# Wine	                    Wine classification
# Breast Cancer	            Classification
# Digits	                Handwritten digit recognition
# California Housing	    House price prediction


# In[3]:


from sklearn.datasets import load_iris
iris = load_iris()
print(iris)


# In[4]:


iris = load_iris()
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)
df["target"] = iris.target
print(df.head())


# In[5]:


import numpy as np
from sklearn.impute import SimpleImputer

data = [
    [10,20],
    [15,np.nan],
    [20,30],
    [np.nan,40]
]

imputer = SimpleImputer(strategy="mean")
new_data = imputer.fit_transform(data)
print(new_data)


# In[6]:


from sklearn.preprocessing import LabelEncoder

data = ["Male", "Female", "Male", "Female"]

encoder = LabelEncoder()

result = encoder.fit_transform(data)

print(result)


# In[7]:


from sklearn.preprocessing import OneHotEncoder
data = [["Vadodara"],["Ahmedabad"],["Surat"]]
encoder = OneHotEncoder(sparse_output=False)
result = encoder.fit_transform(data)
print(result)


# In[8]:


from sklearn.preprocessing import StandardScaler
data = [
    [10,100],
    [20,200],
    [30,300]
]
scaler = StandardScaler()
result = scaler.fit_transform(data)
print(result)


# In[9]:


from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

result = scaler.fit_transform(data)
print(result)


# In[10]:


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

iris = load_iris()
x = iris.data
y = iris.target

x_train, x_test, y_train,y_test = train_test_split(
    x,y,test_size=0.2,random_state=42
)
print("Tranning data :", x_train.shape)
print("Testing data:",x_test.shape)


# In[11]:


# Algorithm	                             Purpose
# Logistic Regression	                     Predicts class probabilities
# Decision Tree	                         Makes decisions using tree structures
# Random Forest	                         Combines multiple decision trees
# K-Nearest Neighbors	                     Classifies using nearby observations
# Support Vector Machine	                 Finds a separating boundary
# Naive Bayes	                             Uses probability-based classification
# Gradient Boosting	                     Combines sequentially improved models


# In[12]:


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data = load_breast_cancer()

X = data.data
y = data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression(max_iter=5000)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Predictions:", predictions)

print("Accuracy:", accuracy_score(y_test, predictions))


# In[13]:


from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train,y_train)
prediction = model.predict(X_test)
print(prediction)


# In[14]:


from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X_train,y_train)
prediction = model.predict(X_test)
print(prediction)


# In[18]:


from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=5)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(predictions)


# In[19]:


from sklearn.svm import SVC

model = SVC(kernel="linear")

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(predictions)


# In[24]:


from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

X,y = make_regression(
    n_samples=100,
    n_features=1,
    noise=10,
    random_state=42
)
X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size = 0.2, random_state=42
)
model = LinearRegression()

model.fit(X_train, y_train)
prediction = model.predict(X_test)
print("Prediction : ",prediction)
print("Model Score:",model.score(X_test,y_test))


# In[28]:


from sklearn.tree import DecisionTreeRegressor
model =  DecisionTreeRegressor(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(predictions)


# In[29]:


from sklearn.ensemble import RandomForestRegressor
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(predictions)


# In[31]:


from sklearn.cluster import KMeans
import numpy as np
data = np.array([
    [10,20],
    [12,22],
    [50,60],
    [52,62],
    [80,90],
    [82,92]
])
model = KMeans(n_clusters=3,random_state=42,n_init=10)

model.fit(data)

print("cluster Labels:",model.labels_)
print("Cluster Centers:",model.cluster_centers_)


# In[35]:


from sklearn.cluster import DBSCAN
model = DBSCAN (eps=5,min_samples=2)
model.fit(data)
print(model.labels_)


# In[40]:


# from sklearn.metrics import accuracy_score
# accuracy = accuracy_score(y_test, predictions)
# print("Accuracy : ", accuracy)


# In[39]:


# from sklearn.metrics import confusion_matrix
# cm = confusion_matrix(y_test, predictions)
# print(cm)


# In[38]:


# from sklearn.metrics import classification_report

# print(classification_report(y_test, predictions))


# In[41]:


from sklearn.metrics import mean_absolute_error

print(mean_absolute_error(y_test, predictions))


# In[42]:


from sklearn.metrics import mean_squared_error

print(mean_squared_error(y_test, predictions))


# In[43]:


from sklearn.metrics import r2_score

print(r2_score(y_test, predictions))


# In[44]:


import numpy as np
rmse = np.sqrt(mean_squared_error(y_test, predictions))
print("RMSE : ",rmse)


# In[49]:


from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris

iris = load_iris()

X = iris.data
y = iris.target

model = RandomForestClassifier(random_state=42)

scores = cross_val_score(
    model, X, y, cv=5
)

print("Scores:", scores)
print("Average:", scores.mean())


# In[51]:


from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestRegressor

# Create model
model = RandomForestRegressor(random_state=42)

# Define parameters
params = {
    "n_estimators": [50, 100, 150],
    "max_depth": [None, 5, 10]
}

# Grid Search
grid = GridSearchCV(
    model,
    params,
    cv=5,
    scoring="r2",
    n_jobs=-1
)

# Train model
grid.fit(X_train, y_train)

# Results
print("Best Parameters:", grid.best_params_)
print("Best Score:", grid.best_score_)

# Best model
best_model = grid.best_estimator_


# In[52]:


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))


# In[53]:


import joblib

joblib.dump(model, "my_model.pkl")

print("Model Saved Successfully")


# In[54]:


import joblib

loaded_model = joblib.load("my_model.pkl")

print("Model Loaded Successfully")


# In[56]:


# prediction = loaded_model.predict([[5.1, 3.5, 1.4, 0.2]])

# print("Prediction:", prediction)


# In[ ]:




