class Student:
    # data or attributes
    # instance attributes
    # class attributes

    # behaviors or methods
    # instance methods
    # class methods
    # static methods

    college_name = "Aurora"  # 2 bytes
   # ram 8 gb
   # total bytes 18 bytes

   # ram 8 gb
   # total bytes 12+2 bytes

    def __init__(self, name, rollnum):
        self.name = name
        self.rollnum = rollnum
        # self.college_name = "Aurora"

    def display(self):
        return f"my name is {self.name} and my rollnum is {self.rollnum} and my collehge name {Student.college_name}"

    @classmethod
    def change_name(cls, newname):
        cls.college_name = newname

    @staticmethod
    def add(a, b):
        return a+b


saiobj = Student("sai", 12)
# print(saiobj.name)
# print(saiobj.rollnum)
# print(Student.college_name)
print(saiobj.display())

Student.change_name("auroranew")
joyobj = Student("joy", 14)
# print(joyobj.name)
# print(joyobj.rollnum)
# print(Student.college_name)
print(joyobj.display())

satyaobj = Student("satya", 15)
# print(satyaobj.name)
# print(satyaobj.rollnum)
# print(Student.college_name)
print(satyaobj.display())
print(Student.add(2, 3))
