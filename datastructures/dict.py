data = [
{"customer": "A", "amount": 1000},
{"customer": "B", "amount": 2000},
{"customer": "A", "amount": 3000}
]
 
 
# Output:
# {"A": 4000, "B": 2000}

result={}
for d in data:
    
        customer=d["customer"]
        amount=d["amount"]

        if customer in result:
                result[customer]+=amount
        else:
                result[customer]=amount

print(result)