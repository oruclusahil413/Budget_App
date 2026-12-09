class MainBank:
    def __init__(self, bank_name, commission_rate, interest_rate):
        self.bank_name = bank_name
        self.commission_rate = commission_rate
        self.interest_rate = interest_rate


class Unibank(MainBank):
    def __init__(self, commission_rate=0.015, interest_rate=0.06):
        super().__init__("Unibank", commission_rate, interest_rate)


class KapitalBank(MainBank):
    def __init__(self, commission_rate=0.01, interest_rate=0.05):
        super().__init__("Kapital Bank", commission_rate, interest_rate)


class ABB(MainBank):
    def __init__(self, commission_rate=0.012, interest_rate=0.065):
        super().__init__("ABB", commission_rate, interest_rate)


class PashaBank(MainBank):
    def __init__(self, commission_rate=0.02, interest_rate=0.07):
        super().__init__("Pasha Bank", commission_rate, interest_rate)
