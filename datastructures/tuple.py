# initialization of tuple in diff ways
point=(10,20)
print(point)
point=(10,)
# point[0]=100 error
colours="red","green","yellow","blue","white","black" #we can intialize without braces also in tuple python allows it
print(colours)
print(point)

#what should we do when single element how we define
temp=(5) #it leads to a variable not a tuple
print(temp)
temp1=(5,) #it is the process of define single tuple element
print(temp1)
temp2=() #it is an empty tuple
print(temp2)
# methods present in tuple

print(point.count(10))# which is used to count of items
print(colours.index("red"))#which is used to know the index of a element