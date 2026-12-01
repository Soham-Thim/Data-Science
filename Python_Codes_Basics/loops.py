#!/usr/bin/env python
# coding: utf-8

# In[2]:


#The range() function generates a sequence of numbers.
for i in range(5):
    print(i)


# In[3]:


#range(start, stop)
for i in range(5,10):
    print(i)


# In[4]:


# range(start, stop, step)
for i in range(2,20,2):
    print(i)


# In[5]:


# Loop through a string
name = "soham"
for latter in name :
    print(latter)


# In[7]:


# Loop through a list
alpha = ["a","b","c","d"]
for words in alpha:
    print(words)


# In[1]:


i = 1
while i <= 6:
    print(i)
    i +=1


# In[2]:


for i in range(1,10):
    if i == 8 :
        break
    print(i)


# In[4]:


# continue statement skips the current iteration and moves to the next iteration.
for i in range(1,10):
    if i == 5:
        continue
    print(i)


# In[11]:


# pass statement does nothing. It acts as a placeholder.
for i  in range(2, 20):
    pass
print("Program over")


# In[17]:


for i in range(1,3):
    for j in range(1,3):
        print(i,j)


# In[18]:


# Practical program: Multiplication table
num = int(input("Enter a Number: "))
for i in range(1, 11):
    print(num," x ",i," ",i*num)


# In[20]:


# Practical program: Factorial
num = int(input("Enter a Number: "))
factorial = 1
for i in range(1, num+1):
    factorial *= i
print("Factorial :", factorial)


# In[24]:


num = int(input("Enter a Number: "))
if num <= 1:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5)+1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")


# In[26]:


num = int(input("Enter a Number: "))
a = 0
b = 1
for i in range(num):
    print(a, end=" ")
    a, b=b,a+b


# In[ ]:




