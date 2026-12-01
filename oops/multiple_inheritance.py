
# without inheritance

# class Father:
#     def eat(self):
#         print("i can eat")

#     def walk(self):
#         print("i can walk")


# class Mother:
#     def cook(self):
#         print("i can cook")

#     def readnovel(self):
#         print(" i can read novels")


# class Son:
#     def eat(self):
#         print("i can eat")

#     def walk(self):
#         print("i can walk")

#     def cook(self):
#         print("i can cook")

#     def readnovel(self):
#         print(" i can read novels")


# raviobj = Son()
# raviobj.eat()


# with multiple inheritance


class Father:
    def __init__(self, name, height):
        self.name = name
        self.hgt = height
        print("father class constructor called")

    def eat(self):
        print("father can eat")

    def walk(self):
        print("i can walk")


class Mother:
    def __init__(self, color):
        self.color = color
        print("mother class constructor called")

    def eat(self):
        print("mother can eat")

    def cook(self):
        print("i can cook")

    def readnovel(self):
        print(" i can read novels")


class Son(Father, Mother):
    def __init__(self, name, height, color, IsBike):
        Father.__init__(self, name, height)
        Mother.__init__(self, color)
        self.IsBike = IsBike
        print("son class constructor called")

    def sleep(self):
        print("son can sleep")

    def prints(self):
        print(f"height is {self.hgt}")

    def display(self):
        # self.eat()
        Father.eat(self)
        Mother.eat(self)
        self.cook()
        self.readnovel()
        self.walk()
        print(
            f"my father name is {self.name} and height is {self.hgt} and moother color is {self.color} and i have bike {self.IsBike}")


# if __name__ == "__main__":
raviobj = Son("hari", 6.7, "red", "yes")
raviobj.display()
# print(raviobj.name)
# print(raviobj.color)
# print(raviobj.IsBike)
# raviobj.eat()
# raviobj.cook()
# Father.eat(raviobj)
# Mother.eat(raviobj)
# raviobj.sleep()
# print(Son.mro())


# father
# mother
# son
# hari
# red

# a = "10"
# x = int(a)
# print(type(x))
