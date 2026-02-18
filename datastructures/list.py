numbers=[10,20,30,40,50,60]
numbers.append(70)
print(numbers[-1])
print(numbers[0])
numbers[3]=90
print(numbers[3])
numbers.insert(2,900)
print(numbers[2])
numbers.extend([60,70])#it will add multiple items in last

print(numbers.pop())#it will retrieve last number not remove
numbers.remove(900)
numbers.pop(3)
# numbers.clear()
print(numbers)
# slicing

print(numbers[0:3])
print(numbers[::2])
print(numbers[:-1])
print(numbers[-1:0])
print(numbers[::-1]) #to reverse the list
numbers.sort()
print(numbers[0:])
numbers.sort(reverse=True)#to reverse the list
print(numbers[0:])
print(max(numbers))
print(f"the minimum numbers from the list is:{min(numbers)}")
print(f"sum of the items:{sum(numbers)}")
print(f"length of the list:{len(numbers)}")

# print(numbers)
# print(numbers)
# for i in numbers:
#     print(i)
