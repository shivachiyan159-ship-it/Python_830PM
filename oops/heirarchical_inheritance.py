class Father:
    def __init__(self, name, height):
        self.height = height
        self.FatherName = name

    def eat(self):
        print("i can eat")

    def walk(self):
        print("i can walk")


class Son(Father):
    def __init__(self, fathername, height, IsBike, name):
        self.name = name
        Father.__init__(self, fathername, height)
        self.Bike = IsBike

    def sleep(self):
        print(" i can sleep")

    def display(self):
        print(
            f"my name is {self.name} and my fathername is {self.FatherName} and my father height is {self.height} and i ahave bike {self.Bike}")


class Daughter(Father):
    def __init__(self, name, height, color):
        Father.__init__(self, name, height)
        self.color = color

    def cook(self):
        print("i can cook")

    def dispaly(self):
        print(
            f"my fathername is {self.FatherName} and my father height is {self.height} and i my color {self.color}")


sonobj = Son("sai", 5.7, "yes", "ravi")
sonobj.eat()
sonobj.walk()
sonobj.sleep()
print(sonobj.Bike)
print(sonobj.name)
sonobj.display()

# daobj = Daughter("sai", 5.7)
# daobj.eat()
# daobj.walk()
# daobj.cook()
# print(daobj.name)

daobj1 = Daughter("hari", 6.2, "red")
# daobj1.eat()
# daobj1.walk()
# daobj1.cook()
# print(daobj1.name)

daobj1.dispaly()
# error  1
# output 4
# nota 8
