import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname = 'bank_system',
        user = 'postgres',
        password = 'MILM1234',
        host = 'localhost',
        port = 5432
    )
get_connection()
