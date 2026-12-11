class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
        else:
            raise ValueError("Deposit amount must be greater than 0")
        
    def withdraw(self,amount):
        if amount > self.balance:
            raise ValueError("Balance is too low")
        else:
            if amount > 0:
                self.balance -= amount
            else:
                raise ValueError("Amount must be greater than 0")

    def show_balance(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")

acc = BankAccount("Sam", 100)
acc.deposit(50)
acc.withdraw(30)
acc.show_balance()        # 120

try:
    acc.withdraw(500)
except ValueError as e:
    print("Error:", e)

try:
    acc.deposit(-10)
except ValueError as e:
    print("Error:", e)
    