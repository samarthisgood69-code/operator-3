#Python program to illustrate the use
x = 5 
if (type (x) is int): 
    print("true")
else:
    print("false")
x = 5.4 
if (type(x)is not float):
   print("true")
else:
    print("false")
x = [1,2,3]
y = [1,2,3]
if (x is y):
    print("x & y same identity")
else :
    print("x and y are different memory alllocation")
y = 30
if (x is not y):
   print("x and y are different identity")
