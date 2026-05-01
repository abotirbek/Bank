# Client has money, sends or receives money, converts money
from user_db import change_balance, fill_balance, get_balance_full_name, get_balance
import requests

class Customer:
    def __init__(self, passport_number, name, last_name, date_of_birth, phone_number, password):
        self.__passport_number = passport_number
        self.name = name
        self.last_name = last_name
        self.__date_of_birth = date_of_birth
        self.__phone_number = phone_number
        self.__password = password

    def get_password(self):
        return self.__password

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

    def transaction(self, card_number, amount, self_id):
        balance = get_balance(self_id)
        if isinstance(amount, int):
            if amount >= 0:
                if data > balance:
                    data = change_balance(card_number, amount, self_id)
                    return data
                else: raise ValueError("Balance is insufficient!")
            else: raise ValueError("Amount is negative or zero!")
        else: raise ValueError("Amount must be integer!")

    def conversion(self, currency, amount):
        currency_url = "https://cbu.uz/ru/arkhiv-kursov-valyut/json/"
        response = requests.get(currency_url)
        data = response.json()
        for d in data:
            print(f"{d['CcyNm_EN']} ({d['Ccy']}) --- {d['Rate']} UZS")
        for d in data:
            if currency ==d['Ccy']:
                converted_amount = amount * d['Rate']
                unit = d['Ccy']
        return f"{converted_amount} {unit}"

    def get_balance_in(self, target_currency, rate):
        if target_currency == "UZS":
            return self.balance
        return self.balance * rate

    def view_balance(self, rate):
        return self.card_owner.get_balance_in(self.currency, rate)

    def view_account(self, customer_id, account_id):
        data = get_balance_full_name(customer_id, account_id)
        name, last_name, balance = data[0], data[1], data[2]
        answer = f"""
{name} {last_name}
Total balance: {balance} UZS

Password: {Customer.get_password(self.account_owner)}"""
        return answer

class Card:
    def __init__(self, card_owner, card_number, currency):
        self.card_owner = card_owner
        self.card_number = card_number
        self.currency = currency

    def __new__(cls, card_owner, *args, **kwargs):
        if isinstance(card_owner, Account):
            return super().__new__(cls)
        else:
            raise ValueError('Card Holder does not exist!')