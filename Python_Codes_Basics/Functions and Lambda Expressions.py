#!/usr/bin/env python
# coding: utf-8

# In[2]:


def greet():
    print("Welcom to Python")
greet()


# In[3]:


def greet(name):
    print("Hello",name)
greet("Soham")


# In[4]:


def add(a,b):
    print("Addition : ",a+b)
add(50,62)


# In[5]:


def add(a,b):
    return a + b
result = add(10,60)
print(result)


# In[8]:


# Types of function arguments
# Positional arguments

def student(name, age):
    print(name,age)
student("Tony",22)

# Keyword arguments
student(age = 20, name = "Thor")


# In[9]:


# Default arguments
def greet(name = "Student"):
    print("Hello",name)
greet()
greet("Wanda")


# In[10]:


# Variable-length arguments (*args)
def total(*numbers):
    print(sum(numbers))
total(10,20)
total(10,20,30,40)


# In[11]:


# eyword variable-length arguments (**kwargs)
def student(**details):
    print(details)
student(name="Soham", age=21, course="BCA")


# In[12]:


# Local variable
def show():
    x = 10
    print(x)

show()


# In[13]:


# Global variable

x = 100

def show():
    print(x)

show()


# In[14]:


x = 10

def change():
    global x
    x = 50

change()

print(x)


# In[15]:


# Lambda expressions

square = lambda x:x*x
print(square(6))


# In[17]:


add = lambda a,b : a + b
add(50,60)


# In[23]:


check = lambda x : "Even" if x % 2 == 0 else "odd"
print(check(10))
print(check(7))
check(12)


# In[1]:


numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * 2, numbers))

print(result)


# In[2]:


numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)


# In[3]:


def factorial(n):
    result = 1
    for i in range(1,n + 1):
        result *= i
    return result
num = int(input("Enter a number :"))
print("Factorial : ", factorial(num))


# In[4]:


def find_max(numbers):
    return max(numbers)

numbers = [10, 50, 20, 80, 30]

print("Maximum:", find_max(numbers))


# In[6]:


def cal_per(marks):
    total = sum(marks)
    per = total/len(marks)

    return per

marks = [55,94,61,37,82,64]
result = cal_per(marks)
print("Percentages : ", result)


# In[ ]:




