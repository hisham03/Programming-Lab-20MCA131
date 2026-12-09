class BankAccount:
    def __init__(self, accno, name, acctype, balance):
        self.accno = accno
        self.name = name
        self.acctype = acctype
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Balance after deposit:", self.balance)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Balance after withdrawal:", self.balance)
        else:
            print("Insufficient balance")


accno = input("Enter account number: ")
name = input("Enter name: ")
acctype = input("Enter account type: ")
balance = float(input("Enter initial balance: "))

b = BankAccount(accno, name, acctype, balance)

amount = float(input("Enter deposit amount: "))
b.deposit(amount)

amount = float(input("Enter withdrawal amount: "))
b.withdraw(amount)

print("Final balance:", b.balance)