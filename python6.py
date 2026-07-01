#Q1. Create a class Animal with attributes name and sound, and a method speak() that prints "<name> says <sound>!". Create a subclass 
# Dog that adds a method fetch() printing "<name> fetches the ball!". Create a Dog("Rex", "Woof") and call both methods.

class Animal:
    def __init__(self,name,sound):
        self.name = name
        self.sound = sound
        
    def speak(self):
        print(f"{ self.sound } says { self.sound}!!")
    
class Dog(Animal):
    def fetch(self):
        print(f"{self.name} fetches the ball!")
        
dog = Dog("Rex", "Woof")
dog.speak()
dog.fetch ()  

#Q2. Create a Vehicle class taking brand and speed. Create an ElectricCar subclass that adds a battery attribute using super().__init__(),
# and a describe() method that prints brand, speed, and battery.

class Vehicle:
    def __init__(self,brand,speed):
        self.brand = brand
        self.speed = speed
    def Describe(self):
        print(f"{self.brand} - top speed {self.speed}km/h")

class ElectricCar(Vehicle):
    def __init__(self, brand, speed,battery_KWH):
        super().__init__(brand, speed)
        self.battery = battery_KWH
        
Tesala = ElectricCar("Tesala",250,100)   
Tesala.Describe()

#Q3. Create a base class Employee with a get_bonus() returning salary * 0.10. Create subclasses Manager (25%) and Intern (fixed 500) 
# that override get_bonus(). Print each one's bonus.

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def get_bonus(self):
        return self.salary * 0.10
    def summary(self):
        print(f"{self.name}: salary=${self.salary:,}, bonus=${self.get_bonus():,.0f}")
    
class Manager(Employee):
    def get_bonus(self):
        return self.salary * 0.25

class Inter(Employee):
    def get_bonus(self):
        return  500
    
emp = Employee("Alice",20000)
mgr = Manager("Bob",80000)
itn = Inter("Carol",5000)
emp.summary()
mgr.summary()
itn.summary()    

#Q4. Create a Shape base class with an area() method returning 0 and an info() method that prints the area. Create Rectangle and 
#Circle subclasses that override area(). Show that info() prints the correct area for each.

class Shape:
    def area(self):
        return 0

    def info(self):
        print("Area =", self.area())


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


# Objects
r = Rectangle(5, 4)
c = Circle(3)

# Print areas
r.info()
c.info()

#Q5. Create a Square class that inherits from Rectangle and reuses the rectangle's __init__ via super(), passing the same side for 
# width and height.
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)   # Pass side as both width and height


# Create object
s = Square(5)

print("Width:", s.width)
print("Height:", s.height)
print("Area:", s.area())


#Q7. Create a Logger class with a log(msg) method. Create a TimestampLogger subclass that overrides log() to prepend the current time, but
#still calls the parent's log() via super().

class Logger:
    def log(self,msg):
        print(f"[LOG] {msg}")
class TimestampLogger(Logger):
    def log(self,msg):
        from datetime import datetime
        ts = datetime.now().strftime("%H:%M:%S")
        super().log(f"[{ts}]{msg}")
        
t1 = TimestampLogger()
t1.log("Application is started")

#Q8. Create two classes Flyable (method fly()) and Swimmable (method swim()). Create a Duck class that inherits from both and adds quack().
# Call all three methods on a Duck instance.

class Flyable:
    def fly(self):
        print("I can fly")
class Swimmable:
    def swim(self):
        print("I can swim")
class Duck(Flyable,Swimmable):
    def quack(self):
        print("I can Quack")

donald = Duck()
donald.fly()
donald.swim()
donald.quack()

#Q10. Create a JSONMixin with a to_json() method that serializes self.__dict__. Create a User class (name, email) that uses the mixin
# and print user.to_json().

class JSONMixin:
    def to_json(self):
        import json
        return json.dumps(self.__dict__, default=str)

class User(JSONMixin):
    def __init__(self, name, email):
        self.name  = name
        self.email = email

u = User("Alice", "alice@example.com")
print(u.to_json())   

#Q9. Build a diamond hierarchy: A with hello(), then B(A) and C(A) each overriding hello(), then D(B, C).
# Create a D object, call hello(), and also print D.__mro__.

class A:
    def hello(self):print("Hello from A")
    
class B(A):
    def hello(self): print("Hello from B")
    
class C(A):
    def hello(self):print("Hello from C ")

class D(B,C):
    pass
d = D()
d.hello()
print(D.__mro__)

#Q11. Create a Person class with name and age. Create a Student subclass adding student_id, and override __str__ so printing a student
# shows all three fields

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Student ID: {self.student_id}"


s1 = Student("Vartika", 20, "varti12")
print(s1)

            

 



    
    

 

