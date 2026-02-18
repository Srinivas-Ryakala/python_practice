# try:
#     x=10/0
# except ZeroDivisionError:
#     print("cant divide")

# try:
#     a=int("hehe")
# except (ValueError,TypeError):
#     print("Conversion issue")
# finally:
#     print("end of the coding language")
# try:
#     a=int("123")
# except(ValueError):
#     print("no error")
# else:
#     print("no error occured",a)


try:
    arr=[10,20,30]
    k=arr[6]
except Exception as e:
    print(e)

try:
    x = int(input("Enter a number: "))
    result = 10 / x
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("You entered zero. Can't divide.")
else:
    print("Result is:", result)
finally:
    print("Execution finished.")

