def my_name():
    name="Sonu"      ##Local variable-variables are created inside the function
    print(name)
my_name()


name="Abhi"       ##Global- variables are created inside the python and outside the function
def my_name():
    print(name)
my_name()
print(name)

