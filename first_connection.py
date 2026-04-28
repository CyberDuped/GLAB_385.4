# Import Library
import mysql.connector as mydbconnection
from mysql.connector import Error 

def connect():
    # Establish Connection
    conn = None 

    try:
        conn = mydbconnection.connect(database='classicmodels', user='root', password='toor')
        
        if conn.is_connected():
            print('🟢 Connected to MySQL DB')
    except Error as e:
        print(f'Error: {e}')

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print('🔴 DB Connection Closed')


if __name__== '__main__':
    connect()


# Perform SQL Operations

# Return Results (get results from sql)

# Close connection