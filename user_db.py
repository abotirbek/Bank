from dbname import get_connection

def add_customer(passport_number, name, last_name, date_of_birth, phone_number, password):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute('''
        insert into customer(passport_number, name, last_name, date_of_birth, phone_number, password) values (%s, %s, %s, %s, %s, %s) returning id''',
                       (passport_number, name, last_name, date_of_birth, phone_number, password))
        customer_id = cursor.fetchone()[0]
        connection.commit()
        return customer_id
    finally:
        cursor.close()
        connection.close()

def add_account(balance, customer_id):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute('''
        insert into account(balance, customer_id) values(%s, %s) returning id''',(balance, customer_id))
        account_id = cursor.fetchone()[0]
        connection.commit()
        return account_id
    finally:
        cursor.close()
        connection.close()

def add_card(card_number, status, account_id):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute('''
        insert into card(card_number, status, account_id) values(%s, %s, %s) returning id''', (card_number, status, account_id))
        card_id = cursor.fetchone()[0]
        connection.commit()
        return card_id
    finally:
        cursor.close()
        connection.close()

def get_balance(card_number, amount, user_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    update account
    set balance = balance - %s
    where id = %s
    ''', (amount, user_id))
    cursor.execute('''
    update account a
    set balance = balance + %s
    from card c
    where c.account_id = a.id and card_number = %s''',(amount, card_number))
    connection.commit()
    connection.close()
    cursor.close()

def fill_balance(amount, user_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    update account
    set balance = balance + %s
    where id = %s
    ''', (amount, user_id))
    connection.commit()
    connection.close()
    cursor.close()