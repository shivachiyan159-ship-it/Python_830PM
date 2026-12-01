# print("hi")
# # print(dir())
# print(__name__)


def greet():
    return "hi how are you"


def add(a, b):
    return a+b


if __name__ == "__main__":
    res = greet()
    print(res)
    res1 = add(2, 3)
    print(res1)
