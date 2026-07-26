#!/usr/bin/env python
# coding: utf-8

# In[6]:


s=str(input("Enter the string whose number of words are to be counted"))
c=1
s=s.lstrip()
for i in range(0,len(s),1):
    if(s[i]==" "):
        c+=1
print("Number of words in the string:",c)



# In[ ]:




