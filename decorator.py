class Matematika:

    @staticmethod
    def tambah(a, b):
        return a + b

result = Matematika.tambah(1,2)
print(result)

class BankAccount:
    no = ""
    balance = 0
    active = True

    def __init__(self, no, balance = 0):
        if balance < 0:
            raise ValueError("Balance must be greater than 0")
        
        self.no = no
        self.balance = balance

    def __eq__(self, other):
        return self.no == other.no
    
    def __str__(self):
        return f'Account Number: {self.no}, balance: {self.balance}, status: {self.active}'

    @classmethod
    def disabled(cls, no, balance = 0):
        result = cls(no, balance)
        result.active = False

        return result
    
acc1 = BankAccount("123456", 150000)
print(acc1)

acc2 = BankAccount("123456", 100000)
print(acc2)

print(acc1 == acc2)

acc3 = BankAccount.disabled("1234567", 150000)
print(acc3)

class Category:
    _name = ""

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if name == "":
            raise ValueError("Name must be not empty")
        self._name = name
    
