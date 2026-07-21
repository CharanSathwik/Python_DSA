# class A:
#     def __init__(self,name,age,gender):
#         #Constructor
#         self.name=name #private variable  can be accessed inside of same class which defines with_
#         self._age=age #protected variable can be accessed inside of same class which defines with_
#         self.gender=gender# public variable can be accessed inside of same class and outside of all classes which defines with no prefix
#     def display(self):
#         print(self.__name)
#         print(self._age)
#         print(self._gender)
# a1=A("gayaz",20,"male")
# # a2=A("khasim",20,"female")
# print(a1.display())
# print(a2._age)
# print(a3._gender)

from abc import ABC,abstractmethod
class BankAccount(ABC):
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        self.__balance-=amount
    def getBalance(self):
        return self.__balance
    @abstractmethod
    def interestcalc(self):
        pass
class SavingAccount(BankA/C)
    


class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(Self):
        print("Woof")
class Cat(Animal):
    def sound(self):
        print("Meow")
