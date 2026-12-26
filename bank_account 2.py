class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self.is_active = is_active
        self._history = []

    
    @property
    def balance(self):
        return self._balance

    
    @balance.setter
    def balance(self, value):
        if self.is_active == False:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ باید مثبت باشد")
        self.balance = self.balance + amount
        self._history.append("Deposit: " + str(amount))

    
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance = self.balance - amount
        self._history.append("Withdraw: " + str(amount))

    
    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    
    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    
    def __add__(self, other):
        new_name = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance
        return BankAccount(new_name, new_balance)

    
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if self.is_active == False:
            return False
        if self.balance == 0:
            return False
        return True


def main():
    
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    
    account.deposit(2000)
    account.withdraw(1000)
    account += 500
    print(account.history)
    print("تعداد تراکنش ها:", len(account))
    print(account[0])
    print(account[1])

    
    try:
        account.balance = -500
    except ValueError as e:
        print(e)

    
    try:
        account.withdraw(100000)
    except ValueError as e:
        print(e)

    
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    
    print(account == acc2)
    print(account > acc2)

    
    acc3 = account + acc2
    print(acc3)

    
    account.close_account()
    try:
        account.deposit(1000)
    except ValueError as e:
        print(e)

    
    print(float(account))
    if account:
        print("حساب فعال است و موجودی دارد")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


main()
