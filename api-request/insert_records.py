import psycopg2 as psy
from api_request import mock_fetch_data

def conn_details():
    print('Connecting to PostgrSQL database...')
    try:
        conn = psy.connect(
            host = 'localhost',
            port=5000,
            dbname='db',
            user='db_user',
            password='db_password'
        )
        print(conn)
    except psy.Error as e:
        print(f'Database connection failed: {e}')
        raise

if __name__ == '__main__':
    conn_details()