class DataModel:
    def __init__(self, amount, date, op_type, category,
                 transfer_number, tags, description=""):
        self.amount = amount
        self.description = description
        self.date = date
        self.op_type = op_type
        self.category = category
        self.transfer_number = transfer_number
        self.tags = tags
