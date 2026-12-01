class NokiaMobile:
    def __init__(self, ram, storage):  # 2gb , 512 gb
        self.ram = ram
        self.storage = storage
        print("nokia mobile constructor called")

    def call(self):
        print("i can call")

    def msg(self):
        print("i can message")


class FoldMobile(NokiaMobile):
    def __init__(self, color):  # red
        self.color = color
        print("fold mobile constructor called")

    def Fold(self):
        print("i can fold")

    def UnFold(self):
        print("i can unfold")


class SmartMobile(FoldMobile):
    def __init__(self, ram, storage, color, IsBIke):  # 2gb , 512gb, red
        NokiaMobile.__init__(self, ram, storage)  # 2gb , 512gb
        FoldMobile.__init__(self, color)
        self.Bike = IsBIke
        print("smart mobile construtoir called and intiliaed data")

    def touchscreen(self):
        print("i can touch")

    def touchpad(self):
        self.Fold()
        print("i have touch pad")

    def display(self):
        self.call()
        self.msg()
        self.Fold()
        self.UnFold()
        return f"my ram size is {self.ram} and storage is {self.storage} and color is {self.color} and i have bike {self.Bike}"


# foldobj = FoldMobile()
# foldobj.call()
# foldobj.Fold()
# foldobj.UnFold()


smartobj = SmartMobile("2gb", "512gb", "red", "yes")
result = smartobj.display()
print(result)
# smartobj.call()
# smartobj.Fold()
# smartobj.UnFold()
# smartobj.touchpad()
# print(smartobj.ram)
# print(smartobj.color)
# print(smartobj.Bike)


# output
# nokia mobile called
# flold mobule caaled
# smart mobile construtoir called and intiliaed data

# i acn call
# i can fold
# i can unflold
# i have touch pad
# 2gb
# red
# yes
