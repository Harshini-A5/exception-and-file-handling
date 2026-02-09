#file handling ,Exception handling,error handling
#file handling-for accessing data ata aparticular location of our file we use file handling
#write()
'''a=open("filehandling.txt","w")
a.write("codegnan it solutions")
a.close()
'''
'''a=open("filehandling.txt","w")
a.write("hello codegnan")
a.close()
'''
#append()
'''a=open("filehandling.txt","a")
a.write("welcome")
a.close()'''
'''a=open("filehandling.txt","a")
a.write("all")'''#data will not be appended (no change in the file unless we close it
'''a=open("filehandling.txt","a")
a.write("all")
a.close()'''

'''a=open("filehandling.txt","w")
b=input("enter something:")
a.write(b)
a.close()'''

'''a=open("filehandling.txt","w")
a.write(input("enter something:"))
a.close()'''

'''a=open("filehandling.txt","a")
a.write(input("enter something:"))
a.close()'''

'''a=open("filehandling.txt","a")
b=input("enter something:")
a.write(b)
a.close()'''

#readlines()
'''a=open("filehandling.txt")#run one by one
#print(a.read())#it will display entire content
#print(a.readline())#it will display first line
#print(a.read(9))#it will display n0.of characters
#print(a.readlines())#it will display with\n'''

'''a=open("filehandling.txt")#run one by one
#print(a.read())#it will display entire content
#a.close()
#print(a.readline())#it will display first line
#a.close()
#print(a.read(9))#it will display n0.of characters
#print(a.readlines())#it will display with\n'''

#writelines-it makes every object side by side
'''' a=open("filehandling.txt","w")
b=["pooja","harshini","sravani","hellel","lakshmi"]
a.writelines(b)
a.writelines("\n".join(b))#can print data line by line
a.close()'''

#read files ina location
'''a=open("filehandling.py")#the reading of file is done in the same path in which we are running 
print(a.read())'''

'''a=open("D:\\codegnan\\pythoncd\\feb9\\filehandling.py")
print(a.read())'''

'''a=open("D:\\codegnan\\pythoncd\\feb7(generator &local variables)\\generators.py")
print(a.read())'''
