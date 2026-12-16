#learning python 

import sys

sys.stdout.reconfigure(encoding="utf-8")
class student :
    def __init__(self,name, age):
        self.name = name
        self._age = age
        self.subjects = []
    def introduce(self):
        print("Hello  my name is",self.name)

    university = "JNTUH"

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name
        
    @classmethod
    def change_uni (cls , name):
        cls.university = name
        
    @staticmethod
    def is_sub(sub):
        if subjects.has(sub):
            True
        else :
            False
s = student("yukine",22)
s.change_uni("jntu")
print(student.__dict__)
print(s._age)
s.name = "yukine"
s.introduce()


class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):

        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")
    @balance.getter
    def balance(self):
        return self.__balance

account = BankAccount(10000)

print(account.balance)

account.balance = 20000

print(account.balance)

class Person:
    def __init__(self,name,email):
        self.name = name 
        self.email=email
    def introduce(self):
        print(f"my name is {self.name}")
        print(f"my email is {self.email}")
    
class Student(Person):
    pass
    def __init__(self, name, email,school):
        
        super().__init__(name, email)
        self.school = school
    def introduce(self):
        super().introduce()  
        print(f"my school is {self.school}")
s= Student("sahil","sahilpandit590@gmail.com","jntu")
s.introduce()

class A :
    def tell():
        return " this is a method string"
class B (A):
    pass
class C (A):
    pass
class D (B,C):
    pass
d = D()
print(D.mro())

class Dog():
    @property 
    def sound(self):
        print("Dog barks")

class Cat():
    @property 
    def sound(self):
        print("cat meows")
class Snake():
    @property 
    def sound(self):
        print("snake hisses")
        
animals =[Dog(),Cat(),Snake()]
for animal in animals :
    print(animal.sound)



class UPI:

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class CreditCard:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class Wallet:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Wallet")
        
def payment_process(payment_method,amount):
    payment_method.pay(amount)

payment_process(UPI(),500)

payment_process(CreditCard(),500)

payment_process(Wallet(),500)

class Vector :
    def __init__(self,x,y):
        
        self.x = x
        self.y = y
        
    def __add__(self, other):
        return Vector(
            self.x+other.x
            ,self.y+other.y
            
        )
    def display(self):
        print(f"({self.x},{self.y})")
v1 = Vector(1,2)
v2 = Vector(3,4)

v3 = v1 + v2

v3.display()

from abc import ABC, abstractmethod
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass
class Upi (Payment):
    def pay(self,amount):
        print("upi payment is done with amount ",amount)
class Paypal (Payment):
    def pay(self,amount):
        print("Paypal payment is done with amount ",amount)
        
def payment_process(payment_method, amount):
    payment_method.pay(amount)


payment_process(Upi(), 500)
payment_process(Paypal(), 500)

