# inheritance - creating a new class from alreadye existing class


# Without inheritance

# class Father:
#     # data

#     # behaviors
#     def eat(self):
#         print("i can eat")

#     def walk(self):
#         print("i can walk")


# class Son:
#     # data

#     # behavior
#     def eat(self):
#         print("i can eat")

#     def walk(self):
#         print("i can walk")


# sonobj = Son()
# sonobj.eat()


""" this calss is used
for create inheritance
"""


class Father:
    # data
    # constructor
    def __init__(self, name, height):
        self.name = name
        self.hgt = height
        print("father constructor called")

    # behaviors
    def eat(self):
        print("i can eat")

    def walk(self):
        print("i can walk")


class Son(Father):
    # data
    # constructor
    def __init__(self, name, height, location):
        # explicitly we need to call the parent class constructor
        Father.__init__(self, name, height)
        # super().__init__(name, height)

        self.location = location
        print("son calss constructor called")

    # behavior
    def sleep(self):
        print("i can sleep")

    def display(self):
        print(
            f"my father name is {self.name} and my father height is {self.hgt} and my location is {self.location}")


sonobj = Son("sai", 5.9, "hyd")
sonobj.display()
# print(sonobj.name)
# print(sonobj.hgt)
# print(sonobj.location)
# sonobj.eat()
# sonobj.walk()
# sonobj.sleep()
# print(Son.mro())


# output

# father constructor claaed
# son class constructor called
# sai
# 5.9
