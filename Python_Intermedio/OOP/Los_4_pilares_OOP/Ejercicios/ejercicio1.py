class BankAccount:
    def __init__(self, balance):
        self._balance = balance
        if balance <=0:
            raise ValueError("The balance must be greater than 0")

    def deposit_money(self, amount):
        if amount <=0:
            raise ValueError("The amount to be deposited must be greater than zero.")
        self._balance += amount

    def withdraw_money(self, amount):
        if amount <= 0:
            raise ValueError("The amount to be withdrawn must be greater than zero.")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def get_balance(self):
        print(f"Balance: {self._balance}")

class SavingsAccount(BankAccount):
    def __init__(self, balance, min_balance):
        super().__init__(balance)
        self.min_balance = min_balance
        self._withdraw = 0

        if min_balance <= 0:
            raise ValueError("The minimum balance must be greater than 0.")

    def withdraw_money(self, amount):
        self._balance_differential = self._balance - amount
        
        if self._balance_differential < self.min_balance:
            raise ValueError(f"You cannot withdraw {amount} money; your minimum balance must be {self.min_balance}")

        super().withdraw_money(amount)

try:
    account1 = SavingsAccount(400, 100)
    if account1:
        account1.deposit_money(300)
        account1.get_balance()

        account1.withdraw_money(5000)
        account1.get_balance()
        account1.withdraw_money(0)
        account1.get_balance()
        account1.withdraw_money(0)
        account1.get_balance()
except ValueError as e:
    print(e)
