# Bank gives credit, accepts deposit, monitors money transaction
from datetime import date

class Deposit:
    def __init__(self, customer, amount, period, percentage):
        self.customer = customer
        self.amount = amount
        self.period = period
        self.percentage = percentage

    def increase_money(self):
        today = date.today()





deposit1 = Deposit('Botirbek',2000,24,22)
print(deposit1.increase_money())