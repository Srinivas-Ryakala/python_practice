#initializing the dict
user={"name":"srinu",
      "age":25,
      "city":"Hyd"}
print(user["name"])
user["email"]="test@gmail.com"
print(user["email"])
#print(user["mobilenum"])#here you are getting error while retrieveing
print(user.get("email"))
print(user.get("mobile",""))#which does not throw any error
#if you wanto to add values on exxisting
user["city"]="Benguluru"
print(user["city"])
#if we wnat to remove
print(user.pop("email"))
print(user)
for item in user:
    print(item,user[item])
for item,values in user.items():
    print(item,values)

#if we want only values
for item in user.values():
    print(item)
#methods
print(user.keys()) #which return keys
print(user.values())#which return values
print(user.items())#which return both

user.popitem()#which removes last item
for item in user:
    print(item,user[item])

#update
user.update({"city":"Hyd","age":30})
for item in user:
    print(item,user[item])