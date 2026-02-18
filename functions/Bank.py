class Bank:
    interest_rate=8.0

    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def show_bal(self):
        return f"{self.name}:{self.balance}"
    
    @classmethod
    def change_interests(cls,new_rate):
        cls.interest_rate=new_rate
    @staticmethod
    def is_valid_amount(amount):
        return amount>0
    
Bank.change_interests(8.5)
print(Bank.is_valid_amount(100))
b=Bank("srinu",10000)
print(b.show_bal())
print(b.interest_rate)

