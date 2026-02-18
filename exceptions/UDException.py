class AgeTooLowError(Exception):
    pass
def check_Age(age):
    if age<18:
        raise AgeTooLowError("Age must be 18 or above")
    
try:
    check_Age(int(input("Enter your age: ")))
except AgeTooLowError as e:
    print(e)
else:
    print("submitted successfully")