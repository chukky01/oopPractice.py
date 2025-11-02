# --------- IMPORT EVERYTHING FROM bank_accounts.py ---------
# (assumes BankAccount, InterestRewardsAcct, SavingsAcct are defined there)
from bank_accounts import *

# --------- CREATE BASE ACCOUNTS ---------
# Dave starts with $1,000
Dave = BankAccount(1000, "Dave")
# Sara starts with $2,000
Sara = BankAccount(2000, "Sara")

# --------- BALANCE INQUIRIES ---------
Dave.getBalance()   # prints Dave's opening balance
Sara.getBalance()   # prints Sara's opening balance

# --------- DEPOSIT & WITHDRAWAL TESTS ---------
Sara.deposit(500)          # adds $500 to Sara's balance
Dave.withdraw(100000)      # attempted over-draw → triggers BalanceException
Dave.withdraw(10)          # valid $10 withdrawal

# --------- TRANSFER TESTS ---------
Dave.transfer(10000, Sara) # attempted over-draw → exception caught
Dave.transfer(100, Sara)   # valid $100 transfer (Dave → Sara)

# --------- INTEREST REWARDS ACCOUNT ---------
# Jim gets 5% bonus on every deposit
Jim = InterestRewardsAcct(1000, "Jim")
Jim.getBalance()           # show opening balance
Jim.deposit(100)           # $100 + 5% bonus = $105 added
Jim.transfer(100, Dave)    # normal transfer (no fee)

# --------- SAVINGS ACCOUNT ---------
# Blaze pays $5 fee on every withdrawal
Blaze = SavingsAcct(1000, "Blaze")
Blaze.getBalance()          # opening balance
Blaze.deposit(100)          # 5% bonus applied (InterestRewardsAcct feature)

# Large withdrawal → rejected by fee check
Blaze.transfer(10000, Sara)
# Valid withdrawal: $1,000 + $5 fee = $1,005 removed
Blaze.transfer(1000, Sara)
