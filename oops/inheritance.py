class Company:
    def __init__(self,name,Location):
        self.name=name
        self.Location=Location

    def Info(self):
        print(f"company name:{self.name}, Location:{self.Location}")

class Client(Company):
    def check(self):
        print(f"company name:{self.name}, Location:{self.Location}")
    
c1=Client("Cognine","Hyderabad")
c1.Info()

