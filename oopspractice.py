# class Car:
#     def start(self):
#         print("Car started")
# c1=Car()
# c1.start()

# class Animal():
#     def sound(self):
#         print("Animal makes sound")
# a1=Animal()
# a2=Animal()
# a1.sound()
# a2.sound()
# class Dog():
#     def bark(self):
#         print("Dog is barking")
# d1=Dog()
# d2=Dog()
# d3=Dog()
# d1.bark()
# d2.bark()
# d3.bark()

# class Dog():
#     def sound(self):
#         print(self.name,"is barking")
# d1=Dog()
# d2=Dog()
# d1.name="Tommy"
# d2.name="Bruno"
# d1.sound()
# d2.sound()

# class Dog():
#     def years(self):
#         print(self.name,"is",self.age,"years old")
# d1=Dog()
# d2=Dog()
# d1.name="Tommy"
# d2.name="Bruno"
# d1.age=3
# d2.age=5
# d1.years()
# d2.years()

# class Student():
#     def details(self):
#         print(self.name,"is",self.age,"from",self.course)
# d1=Student()
# d2=Student()
# d1.name="sreeja"
# d1.age=21
# d1.course="csm"
# d2.name="bhagya"
# d2.age=24
# d2.course="cse"
# d1.details()
# d2.details()

# class Mobile():
#     def __init__(self,brand,price):
#         self.brand=brand
#         self.price=price
#     def details(self):
#         print(self.brand,"costs",self.price,"rupees")
# m1=Mobile("samsung",90000)
# m2=Mobile("iphone",60000)
# m1.details()
# m2.details()

# class Employee:
#     company="Microsoft"
#     def __init__(self,name):
#         self.name=name
#     def details(self):
#         print(self.name,"works in",self.company)
# e1=Employee("Ravi")
# e2=Employee("Priya")
# e1.company="Amazon"
# e1.details()
# e2.details()

# class BankAccount():
#     bank="SBI"
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def details(self):
#         print(self.name,self.balance,self.bank)
# a1=BankAccount("Ravi",5000)
# a2=BankAccount("Priya",8000)
# BankAccount.bank="HDFC"
# a1.details()
# a2.details()

# class Animal():
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     pass
# d1=Dog()
# d1.eat()

# class Animal():
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     def bark(self):
#         print("Barking")
# d1=Dog()
# d1.eat()
# d1.bark()

# class Animal():
#     def sound(self):
#         print("Animal makes a sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# d1=Dog()
# d1.sound()

# class Vehicle:
#     def start(self):
#         print("Vehicle starts")
# class Car(Vehicle):
#     def start(self):
#         super().start()
#         print("Car starts")
# c1=Car()
# c1.start()

# class Person():
#     def __init__(self,name):
#         self.name=name
# class Student(Person):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age
#     def details(self):
#         print(self.name,self.age)
# s1=Student("Sreeja",21)
# s1.details()

# class Father():
#     def vehicle(self):
#         print("Car")
# class Mother():
#     def hobby(self):
#         print("Singing")
# class Child(Father,Mother):
#     pass
# c1=Child()
# c1.vehicle()
# c1.hobby()

# class Animal():
#     def sound(self):
#         print("Barking")
# class Dog(Animal):
#     def sound(self):
#         super().sound()
#         print("Barking")
# d1=Dog()
# d1.sound()

# class Person():
#     def details(self):
#         print("I am a person")
# class Student(Person):
#     def study(self):
#         super().details()
#         print("I study")
# class Teacher(Person):
#     def teach(self):
#         super().details()
#         print("I teach")
# s1=Student()
# s1.study()
# t1=Teacher()
# t1.teach()

# class Animal():
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     def bark(self):
#         super().eat()
#         print("Barking")
# class Puppy(Dog):
#     def weep(self):
#         super().bark()
#         print("Weeping")
# p1=Puppy()
# p1.eat()
# p1.bark()
# p1.weep()

# class Person():
#     def details(self):
#         print("I a a person")
# class Student(Person):
#     def study(self):
#         print("Studying")
# class Employee(Person):
#     def work(self):
#         print("Working")
# class Intern(Student,Employee):
#     pass
# i1=Intern()
# i1.details()
# i1.study()
# i1.work()

# class Employee():
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print(self.name,self.salary)
# class Manager(Employee):
#     def __init__(self,name,salary,department):
#         self.department=department
#         super().__init__(name,salary)
#     def show_details(self):
#         print(self.name,self.salary,self.department)
# m1=Manager("sreeja",60000,"developing")
# m1.show_details()
# m1.display()
        
# class Person():
#     def __init__(self,name):
#         self.name=name
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course=course   
# class Employee(Person):
#     def __init__(self,name,course,salary):
#         super().__init__(name,course)
#         self.salary=salary
# class Intern(Student,Employee):
#     def __init__(self,name,course,salary):
#         Person.__init__(self, name)
#         self.course = course
#         self.salary = salary
#     def details(self):
#         print(self.name,self.course,self.salary)
# i1=Intern("Sreeja","CSM",60000)
# i1.details()

# class Car():
#     def start(self):
#         print("Car starts with a key")
# class Bike():
#     def start(self):
#         print("Bike starts with a button")
# c1=Car()
# b1=Bike()
# c1.start()
# b1.start()


# class Calculator:
#     def add(self, a, b, c=0):
#         print(a+b+c)

# c1 = Calculator()
# c1.add(10, 20)


