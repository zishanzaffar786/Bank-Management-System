# Custom Exception
class InsufficientBalanceError(Exception):
    pass


# Parent Class
class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.__balance += amount
        return "Deposit successful"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            raise InsufficientBalanceError(
                "Insufficient balance"
            )

        self.__balance -= amount
        return "Withdrawal successful"

    def account_type(self):
        return "General Account"


# Child Class 1
class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"


# Child Class 2
class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"