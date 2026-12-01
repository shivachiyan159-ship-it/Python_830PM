# class - it is notjing but blueprint
# object - instance of a class

# class MahindraCar:
#     # data (attributes)
#     # behavior (methods)
#     pass


# Tharobj = MahindraCar()
# Tharobj.color = "red"
# Tharobj.wheels = 4

# xuvobj = MahindraCar()
# xuvobj.color = "black"
# xuvobj.wheels = 4

# scorpio = MahindraCar()
# scorpio.color = "white"
# scorpio.wheels = 4


# print(Tharobj.color)
# print(scorpio.color)


class MahindraCar:
    # data(attributes)
    # behaviors(methods)
    # constructor - it is a special member method and it will be called automatically whenever you create the object

    def __init__(self, color, wheels, name):
        self.colr = color
        self.weel = wheels
        self.name = name
        print("mahindra constructor  3 called")

    # def __init__(self, color, wheels, name, height):
    #     self.colr = color
    #     self.weel = wheels
    #     self.name = name
    #     print("mahindra constructor 4 called")

    def start(self):
        print(self.name, " car started")

    def stop(self):
        print(self.name, " car stopped")


tharobj = MahindraCar("red", 4, "thar")
xuvobj = MahindraCar("black", 4, "xuv")
scorpioobj = MahindraCar("white", 4, "scorpio")


print(tharobj.colr)
print(xuvobj.colr)
print(tharobj.name)
print(xuvobj.name)

tharobj.start()
xuvobj.start()


class Student:
    def __init__(self, name, id):
        self.name = name
        self.id = id


studentlist = [{"name": "sai"}, {
    "name": "bhavya", "id": 2}, {"name": "joy", "id": 3}]

studentlst = []
for studentdict in studentlist:  # {"name": "sai", "id": 1}
    stdobj = Student(studentdict["name"], studentdict.get("id", 0))
    studentlst.append(stdobj)


print(studentlst)


# crud
# create
# read
# upodate
# delete
