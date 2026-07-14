# 2. Write a Python program to implement a class named BankAccount with the following requirements:
# The class should contain two instance variables:
# Name (Account holder name)
# Amount (Account balance)
# The class should contain one class variable:
# ROI (Rate of Interest), initialized to 10.5
# Define a constructor (__init__) that accepts Name and initial Amount.
# Implement the following instance methods:
# Display() – displays account holder name and current balance.
# Deposit() – accepts an amount from the user and adds it to the balance.
# Withdraw() – accepts an amount from the user and subtracts it from the balance.
# (Ensure withdrawal is allowed only if sufficient balance exists.)

# CalculateInterest() – calculates and returns interest using the formula:
# Interest = (Amount * ROI) / 100
# Create multiple objects and demonstrate all methods.

class BankAccount:

    ROI = 10.5

    def __init__(self, Name, Amount):
        self.Name = Name
        self.Amount = Amount

    def Display(self):
        print("Account Holder :", self.Name)
        print("Current Balance :", self.Amount)

    def Deposit(self):
        DepositAmount = int(input("Enter amount to deposit : "))
        self.Amount += DepositAmount

    def Withdraw(self):
        WithdrawAmount = int(input("Enter amount to withdraw : "))

        if WithdrawAmount <= self.Amount:
            self.Amount -= WithdrawAmount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def CalculateInterest(self):
        Interest = (self.Amount * BankAccount.ROI) / 100
        return Interest




Obj1 = BankAccount("Shreya", 5000)
Obj2 = BankAccount("Rahul", 8000)

print("----- Object 1 -----")
Obj1.Display()

Obj1.Deposit()
Obj1.Display()

Obj1.Withdraw()
Obj1.Display()

print("Interest :", Obj1.CalculateInterest())

print("\n----- Object 2 -----")
Obj2.Display()

Obj2.Deposit()
Obj2.Withdraw()
Obj2.Display()

print("Interest :", Obj2.CalculateInterest())

