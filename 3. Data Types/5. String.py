name= "sonu abhi hello anu"
print(name)

'''for i in range(len(name)):
    print(name[i])'''

print(name[:3])
print(name[2:8])
print(name[4:-2])
print(name.upper())

'''name= " sonu anu   "
print(name.strip()) '''          ##removing first and last space

print(name.replace("u","y"))

word=name.split(" ")
print(word)

for i in word:
    print(word[2])

print(name.capitalize())
print(name.title())
print(name.find("hello"))

##comparing
name_one= "Abhi"
name_two= "abhi"
name_three= "sonu"
print(name_one==name_two)
print(name_one.casefold()==name_two)    ##To ignore case sensitive char

