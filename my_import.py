# importing in python is the process of loading code from a python module into the current script.
# This allows you to use function and variable defined in the module in your current script,as well
# as any additional modules that the imported module may depends on.

# To import a module in python, you use the import statement followed by the name of the module.
# For example,to import the math module,which provides mathematical functions and constants,you would use the following code:


#  BUILT-IN MODULE LIKE (math,random,os,sys,datetime,collections,itertools,json,re,subprocess,threading,time,functools,hashlib,hmac,heapq,array,bisect,copy,pprint,statistics,typing,unittest,warnings etc)
#  INSTALLED/THIRD-PARTY MODULE LIKE (numpy,pandas,matplotlib,seaborn,scikit-learn,requests,flask,django,tensorflow,beautifulsoup4 etc)
#  CUSTOM MODULE LIKE (user-defined modules created by you or other developers for specific purposes)

# Import the whole module
import  math
result = math.floor(4.67)
print(result)

# Import the whole module with an alias
import math as m
result = m.sqrt(12)
print(result)

# Import specific functions or variables from a module
from math import sqrt , pi
result = sqrt(89) * pi
print(result)


# Import specific functions or variables from a module with an alias
from math import pi as s
print(s)


# Import multiple functions or variables from a module
from math import pi as r ,sqrt as s
print(r ,s(25))
# result = m.sqrt(12)*m.pi
# print(result)

# import tensorflow as tf
# print(tf.__version__)


print(dir(math))
print(math.nan ,type(math.nan))
print(math.log1p)
print(math.modf(3.14))


from math import *

print(sqrt(64))  
print(pi)        

# here we are importing own code which i make
import Rhythm
print (Rhythm.welcome(" Coder"))

import Rhythm
print