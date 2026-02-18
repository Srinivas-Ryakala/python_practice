#defining set
numbers={10,20,20,30,30,40,50,10} 
print(numbers)#it does not follow any order while retrieveing the data
# print(numbers[3]) it wont allow 
#if epty set
s=set()
s.add(40)
s.add(89)
s.discard(20)#it wont throw any error if item is not available
#s.remove(20)#it throws error if item not available
print(s)
s.pop()
print(s)
if 40 in s:
    print(s)
else:
    s.pop()
print(s)

#set operations
a={1,2,3,5}
b={1,4,6}
print(a|b) #which prints both combinely by removing duplictes
print(a&b)#which only print common from both
print(a-b)#which prints present in a that not in b
print(a^b)#which prits not in both a &b
