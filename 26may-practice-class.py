#Create a class Car with attributes brand and price, and print the details using an object.
class Car:
    def __init__(self,make,model):
        self.make = make
        self.model= model
    def diplay_car(self):
        print("make of car is ",self.make)
        print("model of car is ",self.model)

car1 = Car("tata","harrier")
car1.diplay_car()


#2. Create a class Student with a constructor to initialize name and age

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("name is ",self.name)
        print("age is ",self.age)

student1 =Student("Ravi",25)
student1.display()

#. Create a class variable college and print it using both classname and object.

class College:
    year_of_birth = 2020
    name = "DAV public college"

    def display(self):
        print("name is ",self.name)
        print("year_of_birth is ",self.year_of_birth)


college1 = College()

print("print year using ClassName",College.year_of_birth)
print("print name using ClassName",College.name)

print("print year using Object",college1.year_of_birth)
print("print name using Object",college1.name)


college1.display()


# 5.Create multiple objects of a class and show that instance variable store different values.

class User:
    def __init__(self, username, email):
        # Instance variables (unique to each object)
        self.username = username
        self.email = email

    def display_profile(self):
        return f"User: {self.username} | Email: {self.email}"

# Create the first independent object
user1 = User("Alice", "alice@email.com")

# Create the second independent object
user2 = User("Bob", "bob@email.com")

# Display data to prove they store different values
print(user1.display_profile())  # Output: User: Alice | Email: alice@email.com
print(user2.display_profile())  # Output: User: Bob | Email: bob@email.com

# Modifying one object does NOT affect the other
user1.username = "Alice_New"

print("\nAfter updating user1:")
print(user1.display_profile())  # Output: User: Alice_New | Email: alice@email.com
print(user2.display_profile())  # Output: User: Bob | Email: bob@email.com







# Task 6: Create a Class with Class variable and Instance Variables
class Cricket_team:

    age=""   #class var

    def __init__(self,batsman,bowler):
        self.batsman = batsman              #inst. var
        self.bowler = bowler


    def display(self):
        print("best batsman is ",self.batsman)
        print("best bowler is ",self.bowler)
        print("age is ",self.age)

team1 = Cricket_team("Jadeja","Bhuvneshwar")
team1.age=23
team1.display()


class Student:
    def __init__(self):
        self.name = "sameer" # public
        self._age = 20   # protected variable
        self.__adhar= "89r7239847"  #private

class Child(Student):
    def show(self):
        print(self._age)



obj = Child()
obj.show()
print("name",obj.name)
print("ageeeeeeeeeee",obj._age)



class Student:
    def __init__(self):
        self._age = 20   # protected variable

class Child(Student):
    def show(self):
        print(self._age)

obj = Child()
obj.show()



# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


#Access modifier

# 1. public (access all over)
# 2. protected (restricted to sub class or child class when inherited)
# 3. private (restricted within the class only)



















































