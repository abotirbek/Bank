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

def change_balance(card_number, amount, user_id):
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute('''
            update account
            set balance = balance - %s
            where id = %s and balance >= %s
        ''', (amount, user_id))
        cursor.execute('''
            update account a
            set balance = balance + %s
            from card c
            where c.account_id = a.id and card_number = %s
            returning a.id
        ''', (amount, card_number))
        data = cursor.fetchone()
        connection.commit()
        return data[0]
    except Exception as e:
        if connection:
            connection.rollback()
        raise  ValueError('Transaction failed!')
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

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

def get_card_number():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''select card_number from card order by id desc''')
    data = cursor.fetchone()
    cursor.close()
    connection.close()
    return data[0]


def get_balance_full_name(customer_id, account_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    select c.name, c.last_name, a.balance from customer c
    inner join account a on c.id = a.customer_id where c.id = %s and a.id = %s''',
                   (customer_id, account_id))
    data = cursor.fetchall()[0]
    return data[0],data[1],data[2]

def fill_transactions(from_account_id, to_account_id, amount):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    insert into transactions(from_account_id, to_account_id, amount) values(%s,%s,%s)''',
                   (from_account_id, to_account_id, amount))
    connection.commit()
    connection.close()
    cursor.close()

def get_balance(account_id):
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute('''
        select balance from account where id = %s''',(account_id,))
        connection.commit()
        data = cursor.fetchone()
        return data[0]
    finally:
        connection.close()
        cursor.close()