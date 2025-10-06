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
        return conn
    except psy.Error as e:
        print(f'Database connection failed: {e}')
        raise

def create_table(conn):
    create_table_query = '''
    CREATE SCHEMA IF NOT EXISTS dev;
    CREATE TABLE IF NOT EXISTS dev.weather_data (
        id SERIAL PRIMARY KEY,
        city TEXT,
        temperature FLOAT,
        weather_description TEXT,
        wind_speed FLOAT,
        time TIMESTAMP,
        inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        utc_offset TEXT
    );
    '''
    try:
        cursor = conn.cursor()
        cursor.execute(create_table_query)
        conn.commit()
        cursor.close()
        print('Table created successfully.')
    except psy.Error as e:
        print(f'Error creating table: {e}')
        raise

def insert_data(conn, data):
    insert_query = '''
    INSERT INTO dev.weather_data (city, temperature, weather_description, wind_speed, time, utc_offset)
    VALUES (%s, %s, %s, %s, %s, %s);
    '''
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute(insert_query, (
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'][0],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        conn.commit()
        cursor.close()
        print('Data inserted successfully.')
    except psy.Error as e:
        print(f'Error inserting data: {e}')
        raise

if __name__ == '__main__':
    try:
        data = mock_fetch_data()
        connection = conn_details()
        create_table(connection)
        insert_data(connection, data)
    except Exception as e:
        print(f'An error occurred: {e}')
    finally:
        if 'connection' in locals() and connection:
            connection.close()
            print('Database connection closed.')