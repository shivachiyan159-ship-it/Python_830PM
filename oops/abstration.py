# means hiding the implementaion but providing the service
# show only neccessary features
# hide complexity and make simplicity

# what you can do
# you dont want how it works

# real life examples in abstaraction
# listening songs
# start car
# restaranut
# washing machine
# atm machine


class UPI:
    def pay(self):
        # validation
        # authentication
        # logging
        print("paymnet processing.........")


upiobj = UPI()
upiobj.pay()  # abstarction


class FaceBook:
    def login(self):
        # validation
        self.__validate()
        # authentication
        self.__authenticate()
        # token generate
        # logging
        print("login succcessfully")

    def __validate(self):
        # database logic
        print("username and password validationg")

    def __authenticate(self):
        # database logic
        print("username and password authenticating")


faobj = FaceBook()
faobj.login()  # abstarction
