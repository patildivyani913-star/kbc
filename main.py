# Method overriding

# class parent:
#     def show_message(self):
#         print("This is the parent class method")

# class child(parent):
#     def show_message(self):
#         print("this is the child class method")

# obj = child()
# obj.show_message()

# polymorphism

# class Dog:
#     def Sound(self):
#         print("Dog Barks")

# class cat:
#     def Sound(self):
#         print("Cat meows")

# class cow:
#     def Sound(self):
#         print("Cows moos")

# animals = [Dog(),cat(),cow()]

# for animal in animals:
#     animal.Sound()


# Encapsulation code1

# class student:
#     def __init__(self):
#         self.__marks = 80

#     def show_marks(self):
#         print("Marks:",self.__marks)

# s1 = student()
# s1.show_marks()

# Encapsulation code2

# class student:
#     def __init__(self,marks):
#         self.__marks = marks

#     def get_marks(self):
#         return self.__marks
    
#     def check_result(self):
#         if self.__marks > 35:
#             print("pass")
#         else:
#             print("Fail")

# student = student(80)
# student.get_marks()
# student.check_result()

# **abstract Method**

from abc import ABC,abstractmethod

class Animals(ABC):
    @abstractmethod
    def sound(self):
        pass

    @abstractmethod
    def food(self):
        pass

class Dog(Animals):
    def sound(self):
        print("Dog barks")

    def food(self):
        print("Dog eats meat")

class cat(Animals):
    def sound(self):
        print("cat meows")

    def food(self):
        print("cat drinks milk")
        

animals = [Dog(),cat()]

for animal in animals:
    animal.sound()
    animal.food()
    print()


    
 