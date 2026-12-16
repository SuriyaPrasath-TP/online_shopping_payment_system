from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
    def display_message(self):
        print("Payment Processing Started")
class UPI(Payment):
    def process_payment(self, amount):
        charge = amount * 0.02
        total = amount + charge
        print("UPI Payment Amount:", total)
class CreditCard(Payment):
    def process_payment(self, amount):
        charge = amount * 0.05
        total = amount + charge
        print("Credit Card Payment Amount:", total)
class NetBanking(Payment):
    def process_payment(self, amount):
        total = amount
        print("Net Banking Payment Amount:", total)
print("Your order amount is Rs.1000\n")
print("Charges applied for payment method\nUPI: 2%\nCredit Card: 5%\nNet Banking: No charges")
choice=input("\nEnter your choice of payment method (UPI/creditcard/netbanking): ")
if choice.lower() == "upi":
    p1 = UPI()
    p1.display_message()
    p1.process_payment(1000)
elif choice.lower() == "creditcard":
    p2 = CreditCard()
    p2.display_message()
    p2.process_payment(1000)
elif choice.lower() == "netbanking":
    p3 = NetBanking()
    p3.display_message()
    p3.process_payment(1000)
else:
    print("Invalid choice,Please select a valid Payment Method")