# Client has money, sends or receives money, converts money
from user_db import get_balance, fill_balance

class Customer:
    def __init__(self, passport_number, name, last_name, date_of_birth, phone_number, password):
        self.__passport_number = passport_number
        self.name = name
        self.last_name = last_name
        self.__date_of_birth = date_of_birth
        self.__phone_number = phone_number
        self.__password = password

    def get_password(self):
        return {self.__password}

class Account:
    def __init__(self, account_owner, balance):
        self.account_owner = account_owner
        self.balance = balance

    def __new__(cls, account_owner, *args, **kwargs):
        if not isinstance(account_owner, Customer):
            raise ValueError('Account Owner does not exist!')
        return super().__new__(cls)

    def fill_balance(self, amount, self_id):
        if isinstance(amount, int) and amount > 0:
            fill_balance(amount, self_id)

    def transaction(self, card_number, amount):
        if isinstance(amount, int) and amount >= 0:
            get_balance(card_number, amount, self.id)
        else:
            raise ValueError("Amount must not be non integer, negative, or zero")

    def view_account(self):
        answer = f"""
{self.account_owner.name} {self.account_owner.last_name}
Total balance: {self.balance} UZS

Password: {Customer.get_password(self.account_owner)}"""
        return answer

class Card:
    def __init__(self, card_owner, card_number):
        self.card_owner = card_owner
        self.card_number = card_number
    def __new__(cls, card_owner, *args, **kwargs):
        if isinstance(card_owner, Account):
            super().__new__(cls)
        else:
            raise ValueError('Card Holder does not exist!')