"Gestion d'un compte en banque avec dépôt et retrait"
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.history = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Positif.')
        self.__balance += amount
        self.history.append(('dépôt', amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Positif.')
        if amount > self.__balance:
            raise ValueError('Insuffisant.')
        self.__balance -= amount
        self.history.append(('retrait', amount))

    def transfer(self, other: "BankAccount", amount):
        self.withdraw(amount)
        other.deposit(amount)

a = BankAccount('Fiorella', 100)
b = BankAccount('Marina')
a.__balance = 1000000
try:
    a.transfer(b, 30)
except:
    print('Envoi email')

print(a.balance, b.balance)  # 70 30
print(a.history)             # [('retrait', 30)]
try:
    a.withdraw(500)              # ValueError: Solde insuffisant.
except:
    print('Retrait impossible')
