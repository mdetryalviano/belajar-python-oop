class BankAccount:
    __no = ""
    __balance = 0

    def __init__(self, no):
        self.__no = no

    @property
    def balance(self):
        return self.__balance
    
    def topup(self, amount):
        self.__balance += amount

    def cashout(self, amount):
        if (self.__balance < amount):
            raise ValueError("Saldo tidak cukup")
        self.__balance  -= amount

acc = BankAccount("123456789")
print(acc.balance)
acc.topup(1_000_000)
print(acc.balance)
acc.cashout(100_000)
print(acc.balance)