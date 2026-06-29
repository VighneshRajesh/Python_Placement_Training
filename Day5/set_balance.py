class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self._balance = balance
#Getters
    def get_balance(self):
        return self._balance
#Setters    
    def set_balance(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Invalid amount. Balance cannot be negative.")
account=BankAccount("Bavith", 500)
print(account.get_balance())
account.set_balance(250)
print("Total balance after adding", account.get_balance())            