

class BankAccount:
    def __init__(self):
        self.bankBalance = 10000

    def deposit(self,amount):
        self.bankBalance+= amount

    def get_bankBalance(self):
        return f"your bank balance is : {self.bankBalance}"

bank = BankAccount()

bank.deposit(5000)
# print(bank.get_bankBalance())
bank.deposit(200000)
print(bank.get_bankBalance())