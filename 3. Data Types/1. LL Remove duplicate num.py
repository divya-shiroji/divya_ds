## Remove duplicate values and sort ascending and print
Original_values=[1024,-58,0,999,34,999,-3,-40,523,128,12,-3,-67,233,45]
values=list(set(Original_values))
print("The values after removing: ", sorted(values))


Original_values=[1024,-58,0,999,34,999,-3,-40,523,128,12,-3,-67,233,45]
values=set(Original_values)
print("The values after removing: ", sorted(values))

