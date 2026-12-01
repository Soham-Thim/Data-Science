#!/usr/bin/env python
# coding: utf-8

# In[14]:


fruits = ["Mango","Banana","Apple"]
print(fruits)
print(type(fruits))


# In[15]:


print(fruits[0])


# In[16]:


print(fruits[-2])  # Banana


# In[17]:


num = [10,20,30,40,50,60,70,80,90]    
print(num)

#    list slicing      
#    list[start:stop:step]

print(num[1:8:2])
print(num[:4])
print(num[3:])


# In[19]:


fruits.append("Graphes")
print(fruits)
fruits.insert(1, "Banana")


# In[20]:


a = [1, 2, 3]
b = [4, 5, 6]

a.extend(b)

print(a)


# In[21]:


numbers = [10, 20, 30, 40]

numbers.remove(20)

print(numbers)


# In[22]:


numbers = [10, 20, 30]

numbers.pop()

print(numbers)


# In[25]:


num = [10,65,84,97,35,35,64,54,54,61]
print("Maximum : ",max(num))
print("minimum : ",min(num))
print("sum : ",sum(num))
print("Length : ",len(num))
unique_numbers = list(set(num))
print(unique_numbers)


# In[28]:


#Tuple
colors = ("Red", "Green", "Blue")
print(colors)
print(type(colors))
print(colors[0])
print(colors[1])
print(colors[-1])


# In[30]:


num1 = (10,20,30,40,50,60)
print(num1)
print(num1[1:4])   # Slicing


# In[34]:


numbers = (100,200,357,814,940,762,999)
print(numbers.count(100))    #count()	Count occurrences
print(numbers.index(762))    #index()	Find element position


# In[35]:


# SET
numbers = {10, 20, 30, 10, 20}
print(numbers)


# In[36]:


numbers = {10, 20, 30}

numbers.add(40)
print(numbers)

numbers.update([50, 60])
print(numbers)

numbers.discard(20)
print(numbers)


# In[38]:


a = {10,20,30,40}
b = {30,20,10}
print(a | b)  #union
print(a & b)  #Intersection
print(a - b)  #Difference
print(a ^ b)  #Symmetric difference


# In[43]:


#  Dictionary
student = {
    "name" : "Soham",
    "age": 20,
    "course": "BCA",
    "city": "Vadodara"
}
print(student)
print(student["name"])
print(student["age"])
print(student.get("marks", "Not Available"))


# In[44]:


student = {
    "name" : "Soham",
    "age": 20,
    "course": "BCA",
    "city": "Vadodara"
}
for key,value in student.items():
    print(key,":",value)


# In[46]:


Student = {
    "name" : "soham",
    "java" : 80,
    "python" : 89,
    "C++" : 85
}

total = Student["python"]+Student["java"]+Student["C++"]
percentages = total / 3

print("Name : ", Student["name"])
print("Total : ", total)
print("Percatages : ", percentages)


# In[ ]:




