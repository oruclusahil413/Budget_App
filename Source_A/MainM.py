from Account import MainAccount, SavingsAccount
from Banks import Unibank, KapitalBank, ABB, PashaBank
from Withdraw import Withdraw


def select_bank():
    banks = {
        "1": Unibank(),
        "2": KapitalBank(),
        "3": ABB(),
        "4": PashaBank()
    }
    while True:
        print("Bank seçin: Unibank (1) | Kapital Bank (2) | ABB (3) | Pasha Bank (4)")
        choice = input()
        if choice in banks:
            return banks[choice]
        print("Yanlış bank seçimi")


def CreateAccount():
    bank = select_bank()
    print("Write balance")
    balance = float(input())
    while True:
        print("Savings account(S) | Daily-Usage account (A)")
        account_type = input().upper()
        if account_type == "S":
            return SavingsAccount(bank, balance)
        elif account_type == "A":
            return MainAccount(bank, balance)
        else:
            print("Account type error")


myaccount1 = CreateAccount()
print("Bank:", myaccount1.bank.bank_name)
print("İlkin balans:", myaccount1.total_balance)

w = Withdraw(100)
print(w.withdraw_operation(myaccount1))

print("Son balans:", myaccount1.total_balance)
print("Kredit borcu:", myaccount1.total_debts_loan)
print("Kredit siyahısı:", myaccount1.loan_list)
