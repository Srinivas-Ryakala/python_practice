print("Hello world")


if 5+4==int(input("Enter the number :")):
    print("The condition is true and executed successfully")
else:
    print("condition failed")

a=int(input("Enter a value :"))
b=int(input("Enter b value :"))
sum=a+b
if sum==9:
    print(f"sum is:{sum}")
elif sum==20:
    print(f"sum is :{sum}")
else:
    print("no matching")

age=int(input("Enter your age :"))
if age>=18:
    print("you are major")
else:
    print("minor")
users=["srinu","vilva","laxmi","saketh","shirisha"]
for i in  users:
    print(i+" ")

arr=[10,20,30,40,50,60,70]

for i in range(1,len(arr),2):
    print(arr[i])
print()
for i in range(0,len(arr),3):
    if(arr[i]>20):
        print(arr[i])
i=0
while arr[i]>0:
    print(arr[i])
    i=i+1
    if(i+1==len(arr)):
        break

status = 2

match status:
    case 1:
        print("Pending")
    case 2:
        print("Approved")
    case 3:
        print("Rejected")
    case _:
        print("Unknown status")
