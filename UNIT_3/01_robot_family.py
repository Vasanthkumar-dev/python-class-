# class Robot:
#     def __init__(self, name, battery = 100):
#         self.name = name
#         self.battery = battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"
#
# class Drone:
#     def __init__(self, name, battery = 100):
#         self.name = name
#         self.battery = battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"
#     def fly_to(self, altitude):
#         return f"{self.name} climbing to {altitude} m"
#
# print(Robot("Rover", 80).report())
# print(Drone("Falcon", 90).report())
# print(Drone("Falcon", 9).fly_to(50))

# class Robot:
#     def __init__(self, name, battery = 100):
#         self.name = name
#         self.battery = battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"
#
# class Drone(Robot):
#     def __init__(self, name, battery = 100):
#         self.name = name
#         self.battery = battery
#     def report(self):
#         return f"{self.name} [{self.battery}%]"
#     def fly_to(self, altitude):
#         return f"{self.name} climbing to {altitude} m"
#

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def show(self):
#         print(f"Name: {self.name} | Age: {self.age}")
#
# class Student(Person):
#     def __init__(self, name, age, srn):
#         super().__init__(name, age)
#         self.srn = srn
#     def show(self):
#         super().show()
#         print(f"SRN: {self.srn}")
#
# s = Student("Deepa", 19, "R25EV045")
# print(s.show())

'''
    WRITE A BASE CLASS VEHICLE WITH NAME AND WHEELS AND A DESCRIBE() METHOD.
    WRITE car(Vehicle) WHOSE CONSTRUCTOR TAKES NAME AND FUEL, PASSES 4 WHEELS TO THE
    BASE, AND WHOSE describe() CALLS THE BASE VERSION 1ST AND THEN PRINTS THE FUEL
    TYPE.
'''

class Vehicle():
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def describe(self):
        print(f"Name: {self.name}, Wheels: {self.wheels}")

class Car(Vehicle):
    def __init__(self, name, wheels, fuel):
        super().__init__(name, wheels)
        self.fuel = fuel
    def describe(self):
        super().describe()
        print(f"Fuel: {self.fuel}")

Car("Audi", 4, "petrol").describe()


# Multi level Inheritance
# class Machine:
#     def power_on(self):
#         return "Machine is powered on"
# class Robot(Machine):
#     def move(self):
#         return "Moving on wheels"
# class Drone(Robot):
#     def fly(self):
#         return "Flying"
# D=Drone()
# print(D.power_on())
# print(D.move())
# print(D.fly())
# ----------------------------------------------------------------------------------------------
# Hierarchical Inheritance
# class Robot:
#     def __init__(self,name):
#         self.name=name
#     def move(self):
#         return f"{self.name} moving "

# class rover(Robot):
#     def move(self):
#         return f"{self.name} moving on wheels"
# class Drone(Robot):
#     def move(self):
#         return f"{self.name} flying"
# for r in [rover("R1"),Drone("D1"),Robot("Basic")]:
#     print(r.move())

# ----------------------------------------------------------------------------------------------
# class A:
#     def who(self):
#         return "A"
# class B(A):
#     def who(self):
#         return "B"

# class C(A):
#     def who(self):
#         return "C"

# class D(B,C):
#     pass
# print("D().who ->", D().who())
# print("MRO:",[k.__name__ for k in D.mro()])

# ----------------------------------------------------------------------------------------------
class Battery:
    def __init__(self, capacity_mah):
        self.capacity_mah = capacity_mah
        self.charge = 100

    def runtime(self, load_ma):
        return self.capacity_mah * self.charge / 100 / load_ma


class Robot:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery

    def report(self, load_ma):
        hours = self.battery.runtime(load_ma)
        return f"{self.name}: {hours:.2f} h at {load_ma} mA load"


r = Robot("Rover", Battery(10000))
print(r.report(5000))
r.battery.charge = 50