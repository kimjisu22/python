Python 3.13.12 (tags/v3.13.12:1cbe481, Feb  3 2026, 18:22:25) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="hello world"
a.split(" ")
['hello', 'world']
inputData = "5 + 10"
inputData
'5 + 10'
inputData.split(" ")
['5', '+', '10']

num1, operator, num2 = parts
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    num1, operator, num2 = parts
NameError: name 'parts' is not defined. Did you mean: 'vars'?
>>> num1, operator,num2 = inputData.split(" ")
>>> num1
'5'
>>> operator
'+'
>>> num2
'10'
>>> type(operator)
<class 'str'>
>>> a="5 + 10"
>>> a.split(" ")
['5', '+', '10']
>>> a
'5 + 10'
>>> b= a.split(" ")
>>> b
['5', '+', '10']
>>> a= a.split(" ")
>>> a
['5', '+', '10']
>>> 
>>> 
>>> a
['5', '+', '10']
>>> a[0]
'5'
>>> a[1]
'+'
>>> a[2]
'10'
>>> num1 = a[0]
>>> operator = a[1]
>>> num2 = a[2]
>>> num1
'5'
>>> operator
'+'
