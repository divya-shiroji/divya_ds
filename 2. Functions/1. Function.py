##Function is nothing but a block of code
## we can call the function any number of times

def my_name(name):    #parameters
    print("my name is: "+name)

my_name("sonu")   #arguments


##with multiple parameters
def my_details(name,age,location):
    print("Name: "+name)
    print("Age: "+age)
    print("Location: "+location)

my_details("sonu","24","haliyal")

def sum(a,b,c,d):
    print(a+b+c+d)
sum(2,3,4,5)

def my_name(name="Abhi"):
    print("your name is: " +name)
my_name()
