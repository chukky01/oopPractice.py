# ---------- CUSTOM EXCEPTION ----------
# Raised when a transaction would over-draw an account
class BalanceException(Exception):
    pass


# ---------- BASE ACCOUNT CLASS ----------
class BankAccount:
    def __init__(self, initialAmount, acctName):
        # store opening balance and account nickname
        self.balance = initialAmount
        self.name = acctName
        print(f"\nAccount '{self.name}' created.\nBalance = {self.balance:.2f}")

    # -------- READ-ONLY BALANCE INQUIRY --------
    def getBalance(self):
        print(f"\nAccount '{self.name}' balance = ${self.balance:.2f}")

    # -------- DEPOSIT MONEY --------
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("\nDeposit Complete.")
        self.getBalance()          # show new balance

    # -------- INTERNAL PRE-CHECK --------
    # Throws BalanceException if amount > available funds
    def viableTransaction(self, amount):
        if self.balance >= amount:
            return                 # enough money – continue
        else:
            raise BalanceException(
                f"\nSorry, account '{self.name}' only has a balance of ${self.balance:.2f}"
            )

    # -------- WITHDRAW MONEY --------
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount)   # may raise exception
            self.balance = self.balance - amount
            print("\nWithdraw Complete.")
            self.getBalance()
        except BalanceException as error:
            print(f'\nWithdraw interrupted: {error}')

    # -------- TRANSFER TO ANOTHER ACCOUNT --------
    def transfer(self, amount, account):
        try:
            print('\n**********\n\nBeginning Transfer..')
            self.viableTransaction(amount)   # ensure sender has funds
            self.withdraw(amount)            # remove from sender
            account.deposit(amount)          # add to receiver
            print('\nTransfer Complete!\n\n**********')
        except BalanceException as error:
            print(f'\nTransfer interrupted. {error}')


# ---------- DERIVED CLASS #1 – INTEREST REWARDS ----------
# Adds 5 % bonus on every deposit
class InterestRewardsAcct(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount * 1.05)   # 5 % bonus
        print("\nDeposit Complete.")
        self.getBalance()


# ---------- DERIVED CLASS #2 – SAVINGS ACCOUNT ----------
# Inherits interest bonus & adds a fixed withdrawal fee
class SavingsAcct(InterestRewardsAcct):
    def __init__(self, initialAmount, acctName):
        super().__init__(initialAmount, acctName)   # call parent constructor
        self.fee = 5                                # flat fee per withdrawal

    def withdraw(self, amount):
        try:
            # ensure balance covers BOTH amount + fee
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print("\nWithdraw Complete.")
            self.getBalance()
        except BalanceException as error:
            print('\nWithdraw Interrupted: {error}')   # (fixed typo in original)
