#SECTION 1
#Q1 : bankaccount class
class BankAccount :
    def__init__(self) 
    self.__balance = 10000

    def deposit(self,amount):
        self.__balance += amount
        print(f"Deosited ${amount}.new balance: ${self.__balance}")


        def withdraw(self,amount):
            if amount > self.__balance:
                print("Insufficient!")
            else:
                self.__balance-= amount
                print(f"withdraw ${amount}.new balance : ${self.__balalnce}")

                def get_balance(self) :
                    print(f"current balance : ${self.__baklance}")  

#creating 2 objects and performing operations
print ("===Q1: BankAccount===")
acc1 = BankAccount()
acc1.deposit(5000)
acc1.withdraw(3000)
acc1.get__balance()

acc2 = BankAccount()
acc2.deposit(2000)
acc2.withdraw(15000)
acc2.get__balance()


#Q2: Inheritence

class person:
    def walk(self):
        print ("person is walking.")

    def talk(self):
        print("person is talking.")
    

    class Teacher(person):

        def Teacher (person):
           print("teacher is teaching.")


    class student(person):
        def study(self):
            print("student is studying.")  




#Q3: Abstract

from abc import ABC , abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay (self):
        pass
    class Gpay(payment):
        def pay(self):
            print("payment made via Gpay.")

        def receipt(self):
            print("Gpay receipt generated.")
    class creditcard (payment):
        def pay(self):
            print("payment made via credit card")  
        def receipt (self):
            print("credit card receipt generated.")




            print("\n===Q3 : abstract") 
            gpay = Gpay()
            gpay.pay()
            gpay.receipt()

            card = creditcard()
            card.pay()
            card.receipt()


#SECTION 2
#Q4 : Student REGISTRATION System -----
class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass

print("\n===Q4:student Registration System===")
try:
    name = input(input("Enter student name:"))
    age = int(input("enter age:"))
    marks = float(input("enter marks:"))

    if age < 15 or age> 30:
        raise InvalidMarksError(f"age{age}is not valid.. must be between 15 and 30.")
    if marks < 0 or marks >100:
        raise InvaliMarksError (f"marks {marks}are not valid. must be between 0  and 100.")
    print (f"student '{name}' registered successfully!")
except InvalidAgeError as e :
    print(f"InvalidAgeError:{e}")
except InvalidMarksError as e :
    print(f"InvalidMarksError: {e}")
finally:
    print("Registration process complete.")



#Q5: FILE TRANSFER-----
print("\n===Q5: file reader system===")
try:
    filename = input("enter filename to read:")
    with open(filename,'r')as f:
        lines = f.readlines()
    if len(lines)== 0 :
        print("file is empty!")
    else:   
        print(f"total number of lines in file: {len(lines)}")
except FileNotfoundError:
    Print ("file does not exist!")
finally:
    print("operation complete")

#section 3 - DATA STRUCTURES
# Q3: list & tuple operationa---
print("\n=== Q6: lis & tuple operations ====")
cities = {"Mumbai","bangalore","chennai","hyderabad","pune","bhopal","riva","chandigarh"}   
print("first 4 cities :",cities[:4])
print("last 4 cities:", cities[4:])
cities.append("jaipur")
print("after adding new city:",cities)
Cities.pop(0)
print("after removing first city:",cities)
cities("converted to tuple:",cities_tuple)

#Q7 : SET AND DICTIONARY
Print("\n=== Q7: set and dictionary operations===")
students_set= {"aayna","aryan","vishakha","ria","lucky","gautam","rimmi"}
print("set (duplicates removed):",students_set)

students_set.add("khushi")
students_set.add("chirag")
print("after adding two students:",students_set)

students_dict = {
    "aayna": 78,
    "aryan":99,
    "vishakha":68,
    "lucky" : 71,
}
print("\nstudents results:")
for student, marks in students_dict.items():
    if marks >= 75:
        print(f"{students}:{marks} - distinction")
    elif marks >=60:
        print(f"{students}:{marks}- pass")
    else:
        print(f"{students}:{marks}- fail")


#SECTION 4 
import os
import json
#Q8: FILE HANDLING
print("\n===Q8: employee file system===")
with open ("employees.txt","w") as f:
    





