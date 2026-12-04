# REACT APP:
 This is the client

# FETCH:
 this will take the customers order and bring to the serve, this is a function that sends the data and recieves data

# API:
allows the 2 different software to talk 

# SERVER:
this serves as the kitchen window where the waiter will drop and pick up the order

# BACKEND
this will serve as the chef he will cook the food or porccesses data, checks the password, grabs the database and put it in the window to return to the waiter.

# ASYNC:
this will allow us to use await

# AWAIT
it tells the customer to wait the order if the order is having an slow process


# 4 PILLARS OR OOP

#1. ENCAPSULATION - this oop keep the data together, and protecting information inside a class so it cannot be changed or accesss
    for example: in school me, migs, jb, jj, and Nathan's grades are in private so others connnot change it

    PUBLIC
    PROTECTED   
    PRIVATE

class Student:
    def __init__(self):
        self.__grade = 95  # Private attribute that stores the student's grade

    def get_grade(self): # 
        return self.__grade  # allows us to access


student1 = Student()  # Creates an object from the Student class

print(student1.get_grade())  # Calls get_grade() to display the student's grade


# ABSTRACTION - 
it simply means hiding the complicated proccess and showing only important features.
  example: ATM

class ATM:
    def withdraw(self):
        print("Processing your withdrawal...")
        print("Please collect your money.")


atm = ATM()

atm.withdraw()  # this is only method you need to call

and this is the result:
 Processing your withdrawal...
Please collect your money.


# INHERITANCE - 
this simple means allowing a class to get attributes and methods from another class.

 example:

 #Parent class
class Student:
    def introduce(self):
        print("I am a student.")


#Child class
class SeniorStudent(Student):
    pass


student1 = SeniorStudent()

student1.introduce()  # Uses the method inherited from Student


# POLYMORPHISM
it's just repeating the function but it has a different results
 example:
  
  class Animal:
    def speak(self):
        return "..."
 
class Dog(Animal):
    def speak(self):
        return "Woof!"
 
class Cat(Animal):
    def speak(self):
        return "Meow!"
 
for animal in [Dog(), Cat(), Animal()]:
    print(animal.speak())
#Woof!
#Meow!
#...

# JS METHOD:
GET 
POST
DESTROY
DELETE
PATCH 

# AUTHORIZATION 
 - who
# AUTHENTICATION
 - what

 
# HEADERS:
{Content type} - data
{application/json} - written json

# STATUS CODE: 
100 - 199 - Request received, still working on it
200 - 299- Request succeeded (true)
300 - 399 - The page or API moved to a new URL.
400 - 499 - You made a mistake on the frontend (false)
500 - 599 - The backend server crashed or failed  (also false but server is down)

