class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: {amount}")
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

account.deposit(500)
account.withdraw(200)
print(f"Current Balance: {account.get_balance()}")

print("-" * 30)
print("Testing Encapsulation:")
try:
    print(account.__balance)
except AttributeError:
    print("Error: Cannot access private attribute '__balance' directly!")