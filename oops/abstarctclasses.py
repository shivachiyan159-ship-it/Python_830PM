# abstraction is a concept to hide the implementaion
# abstarct class is a machanism to enforce a contract
# abstarct class may contains abstarct methods and non abstarct methods


# class UPI:
#     def pay(self):
#         print("payment processing using UPI")


# class CreditCard:
#     def creditcardpayment(self):
#         print("payment processing using credit card")


# class NetBanking:
#     def netbankingpayment(self):
#         print("payment processing using netbanking")

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def payment(self):
        pass

    def display(self):
        print("diplay info")


class UPI(Payment):
    def payment(self):
        print("upi paymnent processing")


class CreditCard(Payment):
    def payment(self):
        print("creditcard paymnent processing")


class NetBanking(Payment):
    def payment(self):
        print("netabanking paymnent processing")


# upiobj = UPI()
# creditobj = CreditCard()
netobj = NetBanking()
obj = Payment()


# university(JNTU)
# rules
# courese fee - 50000
# coyurses ece , cse , it ,mech

# stanns college(JNTU)
# courese fee - 50000
# ece , cse , it ,mech
# bsc com , bcom

# qis college
# courese fee - 50000
# ece , cse , it ,mech
# bsc com , bcom
