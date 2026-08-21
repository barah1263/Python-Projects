# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 13:08:12 2026

@author: PC
"""

o=int(input("enter number o:"))

operators= input ("enter operators :'+-*/**//' ")

x=int(input("enter number x:"))

if operators ==("+"):
    print(o+x)
elif operators == ("-"):
    print(o-x)
elif operators ==("*"):
        print(o*x)
elif operators == ("/"):
         print(o/x) 
elif operators == ("**"):
         print(o**x)
elif operators == ("//"):
         print(o//x)         
else:
    print("خطأ")
    
         
        