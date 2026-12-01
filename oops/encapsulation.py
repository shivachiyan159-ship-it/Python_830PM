# access specifiers
# public
# protected
# private


class Student:
    def __init__(self, name, id, age):
        self.__name = name  # public
        self.__id = id  # protected
        self.__age = age  # private  _Student__age
        # name mangling _Student__age

    def display(self):
        print(f"age is {self.__age}")

    @property
    def get_name(self):
        return self.name

    @get_name.setter
    def set_name(self, newname):
        self.name = newname

    @property
    def age(self):
        # security mechanism
        role = "student"
        if role == "principle":
            return self.__age
        else:
            return "you dont ahve access to get my age"

    @age.setter
    def age(self, newage):
        role = "student"
        if role == "principle":
            self.__age = newage
        else:
            print("you dont have access to mofigy age")


class CollegeStudent(Student):
    def __init__(self, name, id, age):
        Student.__init__(self, name, id, age)
        # print(self._id)
        # self.__age = 45
        # print(self.__age)  # error


stdobj = CollegeStudent("hari", 10, 23)
print(stdobj.name)


# print(stdobj.__age)  # error

# print(stdobj._id) # python philosophy is  you are adult so you know the rules of protected so better not to use outside.

# types of ways to access private data
# 1. print(stdobj._Student__age)  # name mangling
# 2. through public methods
# stdobj.display()
# 3. through setters and getters properties

print(stdobj.age)
stdobj.age = 45
print(stdobj.get_age)
