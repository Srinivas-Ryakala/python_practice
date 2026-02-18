class InvalidBalanceException(Exception):
    pass
class BalanceNotFoundException(Exception):
    pass

class Bank:
    balance=0
    def __init__(self,balance):
        self.balance=balance
    
    def debit(self,amount):
        if amount>self.balance:
            raise BalanceNotFoundException("balance not found")
        else:
         self.balance-=amount
         print(f"Debited amount:{amount}")
    def credit(self,amount):
        if amount<=0:
            raise InvalidBalanceException("Invalid amount")
        else:
         self.balance+=amount
         print(f"{amount} credited successfully")

b=Bank(10000)
try:
       value=int(input("Enter 1 for debit\n 2 for credit\n"))

       if value==1:
        b.debit(int(input("Enter amount :")))
       else:
          b.credit(int(input("Enter amount :")))
except BalanceNotFoundException as e:
       print(e)
except InvalidBalanceException as e:
       print(e)
else:
       print(f"remaining balance:{b.balance}")