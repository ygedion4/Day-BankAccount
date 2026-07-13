class Bank_Account:
    def __init__(self, owner, number, phone, account_type, branch, balance = 0):
        self.owner = owner
        self.number = number
        self.phone = phone
        self.account_type = account_type
        self.branch = branch
        self.balance = balance
        self.bank = "Zemen Bank"
        self.status = "Active"

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Withdrawal amount must be positive.")
        if amount <= 0:
            raise ValueError("Insufficient funds for withdrawal.")
        self.__balance -= amount

    def statement(self):
        print(f"Bank: {self.bank}")
        print(f"Account Number: {self.number}")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Account Type: {self.account_type}")
        print(f"Branch: {self.branch}")
        print(f"Phone: {self.phone}")

    account1 = Bank_Account("Yared Gedion", "123456789", "555-1234", "Checking", "Main Branch", 1000)

    # Transaction
    account1.deposit(500)
    account1.withdraw(200)
    account1.statement()