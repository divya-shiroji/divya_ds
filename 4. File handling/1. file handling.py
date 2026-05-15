##write mode
'''file= open("C:\\Users\\Divyakumari D Shiroj\\PycharmProjects\\PythonProject2\\Python\\4. File handling\\write.txt","w")

file.write("My name is sonu\n")
file.write("from haliyal")
file.close()'''

##Read mode
'''file=open("C:\\Users\\Divyakumari D Shiroj\\PycharmProjects\\PythonProject2\\Python\\4. File handling\\write.txt","r")
print(file.read())
#print(file.read(10))
#print(file.readlines())
#print(file.readline())

file.close()'''

##Append mode
file=open("C:\\Users\\Divyakumari D Shiroj\\PycharmProjects\\PythonProject2\\Python\\4. File handling\\write.txt","a")
file.write("\nGood Bye")
file.close()