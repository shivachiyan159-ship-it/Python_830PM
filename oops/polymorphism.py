# polymorphism
# poly means many
# morph means forms


# method overloading (method overloading not support python)
# method name same but diffrent arguments
# method overriding
# same method same arguments


# python not suuport method overloading

class CustomMath:
    def add(self, a, b):
        return a+b

    def add(self, a, b, c):
        return a+b+c


custobh = CustomMath()
# custobh.add(2, 3)
print(custobh.add(2, 3, 5))


class CustomMathNew:
    # def add(self, a, b, c=0):
    #     return a+b+c

    def add(self, *a):
        total = 0
        for item in a:
            total = total+item
        return total


custobh1 = CustomMathNew()
print(custobh1.add(2, 3))
print(custobh1.add(3, 5, 6))
print(custobh1.add(3, 5, 6, 8, 9, 10))


# method overiding

class Father:
    def sleep(self):
        print("father can sleep")

    def eat(self):
        print("father can eat")


class Son(Father):
    def eat(self):
        print("son can eat")


sonobj = Son()
sonobj.eat()


# compile time polymorphism or static polymorphism or method overloading
# runtime time polymorphism or dynamic polymorphism or method overriding
