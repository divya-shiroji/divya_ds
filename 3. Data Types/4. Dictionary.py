##stores the multiple values in key value pairs.
from tkinter.font import names

my_details={"name":"sonu",
            "age":24,
            "loc":"haliyal"}
print(my_details)

print(my_details["loc"])
print(my_details["age"])
print(type(my_details))

print(my_details.keys())
print(my_details.values())

my_details["name"]= "Abhi"     #updating values in key
print(my_details)

print("======Adding new value======")

my_details["phone_num"]= 987654345
print(my_details)

for i in my_details.keys():
    print(i)

print("=====Items======")
for k,v in my_details.items():
    print(k,v)

print(len(my_details))

print("========removing item======")
my_details.pop("age")
print(my_details)

del my_details["loc"]
print(my_details)

my_details.popitem()
print(my_details)             ##removing last item



