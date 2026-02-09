#error handling
'''syntaxerror->compile error
   runtime error-> during execution time it will happen
   logic error-> error in logic(cannot be visible)'''
#syntax error:indentationerror,blockexpecting,column
'''for i in range(10):
    print(i)'''

'''for i in range(10)
    print(i)'''

'''for i in range(10):
print(i)'''


#runtime error:type error,value error,zerodovdisionerror
'''a=int(input("a value:"))
b=int(input("b value:"))#0-zerodivision error  if b==another type value error
print(a//b)'''


#logic error
'''a=10
b=20
print(a-b)#it not possible to subtract 20 from 10 but output is generated with out any error as it is not visible'''

'''a=15
b=30
if a<b:
    print("true")#no error'''

'''a=15
b=30
if a>b:
    print("true")'''
