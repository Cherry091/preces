class BankAccount:
    def __init__(self, owner_name, balance=0):
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def get_balance(self):
        print(self.balance)


class SavingsAccount(BankAccount):
    def add_interest(self, interest_rate):
        if interest_rate > 0:
            self.balance += self.balance * (interest_rate / 100)


class CheckingAccount(BankAccount):
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
        else:
            raise ValueError("Insufficient funds")