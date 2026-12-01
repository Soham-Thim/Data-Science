#!/usr/bin/env python
# coding: utf-8

# In[2]:


name = "My Name is Soham"
print(name)
print(len(name))
print(type(name))


# In[5]:


name = """ This is multiline
String !"""
print(name)


# In[6]:


text =("PYTHON")
print(text[0])
print(text[3])
print(text[2])
print(text[-2])


# In[13]:


name = "THIS IS PYTHON"
print(text[0:6:2])
print(text[1:8])
print(text[:5])
print(text[3:])


# In[16]:


text = "Hello World"
print(text.capitalize())
print(text.title())
print(name.upper())
print(name.lower())


# In[17]:


text = "   Hello Python   "

print(text.strip())


# In[19]:


text = "I like Java"

new_text = text.replace("Java", "Python")

print(new_text)

result = text.split()

print(result)


# In[23]:


# String concatenation
a = "Super"
b = "Yoddha"
merge = a + " " + b
print(merge)


# In[24]:


name = "Soham"
age = 21

print(f"My name is {name} and I am {age} years old.")


# In[25]:


print("Hello\nPython")
print("Name:\tSoham")
print("It's Python")


# In[26]:


name = "Doomsday"
new = name[::-1]
print(new)


# In[34]:


word = input("Enter a String : ")

if word.lower() == word.lower()[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# In[41]:


text = "This is Apple"
count = 0
for i in text.lower():
    if i in "aeiou":
        count += 1
print("Total Vowels : ",count)


# In[47]:


text = input("Enter a sentence: ")

words = text.split()

print("Total words:", len(words))


# In[ ]:




