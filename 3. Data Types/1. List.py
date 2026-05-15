#List is set of collection data type and we can store the multiple values in list.
from idlelib.colorizer import prog_group_name_to_tag

a= [2,4,5,3]
print(a)

print(a[2])

print(len(a))

for i in range(len(a)):
    print(a[i])

for i in range(len(a)):
    print(a[2])

print("========Append==========")
a=[2,3,4,6]
print(a)

a.append(5)
print(a)

print("========insert==========")
a=[2,4,3,5]
print(a)
a.insert(2,6)
print(a)

print("=========remove==========")
a=[2,3,4,5]
a.remove(2)
print(a)

print("=========remove last element=========")
a.pop()
print(a)

print("========remove index============")
a=[2,3,4,5]
a.pop(2)
print(a)

print("======remove all=====")
a.clear()
print(a)

print("=====reverse=====")
a=[2,4,3,5]
a.reverse()
print(a)

print("====sort====")
a.sort()
print(a)

a=["a","c","g","d"]
a.sort()
print(a)

print(a.index("c"))

print("=====Nested list=====")
a=[4,[3,2],[1,2,6]]
print(a)

print(a.index(4))
print(a[1])
print(a[2][2])

print("======store types of values ib same list====")
list=[3,5,"sonu",4,7,"abhi","True"]
print(list)

print(list.pop(4))




