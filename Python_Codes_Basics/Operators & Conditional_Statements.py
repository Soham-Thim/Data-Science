#!/usr/bin/env python
# coding: utf-8

# In[8]:


#Arithmetic Operator

a = 50
b = 30

add = a + b
sub = a - b
mul = a * b
div = a / b
modul = a % b
exponent = a ** b
floor_div = a // b

print(add)
print(sub)
print(mul)
print(div)
print(modul)
print(exponent)
print(floor_div)


# In[9]:


# Comparision Operator

a = 10
b = 20

print(a == b)
print(a != b)
print(a < b)
print(a > b)


# In[12]:


# Logical Operator

age = 21

print(age > 18 and age < 30)
print(age < 18 or age > 20)
print(not age > 18)


# In[13]:


# membership operator

fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)
print("Orange" not in fruits)


# In[14]:


# assignment operator

x = 10

x += 5
print(x)

x *= 2
print(x)


# In[15]:


# Conditional statements

#if Statement
age = 20

if age >= 18:
    print("You are eligible to vote")


# In[16]:


# if - else Statement

age = 16

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")


# In[17]:


#if - elif -else statement

marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# In[18]:


# Nested if else 

age = 21
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Entry not allowed")


# In[23]:


number = int(input("Enter a number : "))
if (number %2 == 0):
    print("even number")
else : 
    print("odd number")


# In[4]:


number = int(input("Enter a Number : "))
if number > 0 :
    print("Number is positive ")
elif number < 0 :
    print("Number is Nagative ")
else :
    print("Number is Zero")


# In[6]:


a = int(input("Enter a Number : "))
operator = input("Enter any Operator (+, -, *, /) : ")
b = int(input("Enter a Number : "))
if operator == "+" :
    print("result : ",a+b)
elif operator == "-" :
    print("result : ",a-b)
elif operator == "*" :
    print("result : ",a*b)
elif operator == "/" :
    if b != 0 :
        print("result : ",a/b)
    else:
        print("cannot devide by zero ")
else:
    print("Invalid Operator")


# In[ ]:




