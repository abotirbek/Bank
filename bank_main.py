from user import Customer, Account, Card
from user_db import add_customer, add_account, add_card, get_card_number, fill_transactions

def fill_customer():
    passport_number = int(input('Passport number (14 digits): '))
    name = input('Your name: ')
    last_name = input('Your last name: ')
    date_of_birth = input('Your date of birth (e.g. yyyy-mm-dd): ')
    phone_number = int(input('Phone number without country code: '))
    password = input('New password: ')
    new_customer = Customer(passport_number, name, last_name, date_of_birth, phone_number, password)
    customer_id = add_customer(passport_number, name, last_name, date_of_birth, phone_number, password)
    return new_customer, customer_id

def start_project():
    data = fill_customer()
    new_customer, customer_id = data[0], data[1]
    new_account = Account(new_customer, 0)
    account_id = add_account(0, customer_id)
    card_number = get_card_number()
    card_number += 1
    add_card(card_number,'active',account_id)
    while True:
        choice = int(input(f"""
0 exit
1 fill balance
2 transactions
3 conversion
4 view account

Choose: """))
        match choice:
            case 0: break
            case 1:
                amount = int(input('Amount: '))
                new_account.fill_balance(amount, customer_id)
            case 2:
                card_number = int(input('Card number: '))
                amount = int(input('Amount: '))
                data = new_account.transaction(card_number, amount, account_id)
                fill_transactions(account_id,data,amount)
            case 3: pass
            case 4: print(new_account.view_account(customer_id, account_id))

start_project()