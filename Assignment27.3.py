# 3. Write a Python program to implement a class named Numbers with the following specifications:
# The class should contain one instance variable:
# Value
# Define a constructor (__init__) that accepts a number from the user and initializes Value.
# Implement the following instance methods:
# ChkPrime() – returns True if the number is prime; otherwise returns False.
# ChkPerfect() – returns True if the number is a perfect number; otherwise returns False.
# Factors() – displays all factors of the number.
# SumFactors() – returns the sum of all factors.
# Create multiple objects and call all methods.

class numbers:
    def __init__(self):
        value = 0 

    def accept(self):
        self.value = int(input("enter a number : "))

    def Chkprime(self):
        flag = True
        for i in range(2, self.value):
            if self.value % i == 0:
                flag = False
            break

        if flag:
            print("Prime")
        else:
            print("Not Prime")

    def ChkPerfect(self):
        sum = 0

        for i in range(1, self.value):
            if self.value % i == 0:
                sum += i

        if sum == self.value:
            print("Perfect")
        else:
            print("Not Perfect")

    def factors(self):
        for i in range(1, self.value + 1):
            if self.value % i == 0:
                print(i)

    def sumfactors(self):
        sum = 0

        for i in range(1, self.value + 1):
            if self.value % i == 0:
                sum += i

            return sum
        

obj1 = numbers()
obj2 = numbers()

print("-------object1-------")
obj1.accept()
obj1.Chkprime()
obj1.ChkPerfect()
obj1.factors()
obj1.sumfactors()

print("\n----- Object 2 -----")

obj2.accept()
obj2.Chkprime()
obj2.ChkPerfect()
obj2.factors()
obj2.sumfactors()
