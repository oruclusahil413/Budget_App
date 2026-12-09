class Account:


    def __init__(self, bank, total_balance=0.0, transaction_history=None,
                 total_debts_loan=0.0, total_debts_bank=0.0):
        self.bank = bank
        self.total_balance = total_balance
        self.loan_list = []
        self.transaction_history = transaction_history if transaction_history is not None else []
        self.total_debts_loan = total_debts_loan
        self.total_debts_bank = total_debts_bank


class MainAccount(Account):
    def __init__(self, bank, total_balance=0.0, transaction_history=None,
                 total_debts_loan=0.0, total_debts_bank=0.0):
        super().__init__(bank, total_balance, transaction_history,
                         total_debts_loan, total_debts_bank)
        self.interest_rate = 0.0


    def transfer_to_savings(self, savings_account, amount):

        commission = amount * self.bank.commission_rate
        total_deduction = amount + commission
        if total_deduction > self.total_balance:

            raise ValueError("Balansda kifayət qədər vəsait yoxdur.")
        self.total_balance -= total_deduction
        savings_account.total_balance += amount
        self.transaction_history.append(

            f"Savings köçürmə ({savings_account.bank.bank_name}): -{amount} AZN, komissiya: {commission:.2f} AZN"
        )


class SavingsAccount(Account):

    def __init__(self, bank, total_balance=0.0, transaction_history=None,
                 total_debts_loan=0.0, total_debts_bank=0.0):
        super().__init__(bank, total_balance, transaction_history,
                         total_debts_loan, total_debts_bank)
        self.interest_rate = self.bank.interest_rate

    def apply_interest(self):

        profit = self.total_balance * self.interest_rate
        self.total_balance += profit
        self.transaction_history.append(
            f"Faiz gəliri ({self.bank.bank_name}): +{profit:.2f} AZN"
        )
        return profit
