##Mutable and remove the duplicate values
## for loop is not possible bcz indexing concept is not there
## we can use for each
##can't nested a list [] only nested tuple is possible
a={2,4,2,3,5}
print(a)

'''print(a[2])   #indexing is not available
a.append(3)'''

a.add(1)
print(a)
a.add(8)
print(a)


s={2,3,6,5,4,3,2,8}
print(s)

s.update([9,0])
print(s)

a={2,4,7,9}
b={9,0,2,5}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(b.difference(a))
print(a.symmetric_difference(b))