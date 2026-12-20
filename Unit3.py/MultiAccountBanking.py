class Bank:
    count = 0

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
        Bank.count += 1

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def show(self):
        print(self.name, self.__balance)

    @classmethod
    def total_accounts(cls):
        print("Accounts:", cls.count)

a = Bank("Aman", 5000)
a.deposit(1000)
a.withdraw(500)
a.show()
Bank.total_accounts()