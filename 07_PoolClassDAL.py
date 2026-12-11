# Learning source GPT - Python Connection Pooling class and Add insert_many method to Database Code chat...
# link to direct chat-->  https://chatgpt.com/mbc/6b192111-d32c-83ee-a989-9c0814fabb9mb6 and https://chatgpt.com/c/6b1ac8d3-d234-83e8-8ddb-c48cfaf2961mbf --> Corrupted :)
 

import mysql.connector
from mysql.connector import pooling


class Database:

    def __init__(self):

        self.pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            host="localhost",
            user="root",
            password="--",
            database="mydata"
        )

    def insert(self, table, data):

        connection = self.pool.get_connection()
        cursor = None

        try:
            cursor = connection.cursor()

            # Get column names
            columns = ", ".join(f"`{col}`" for col in data.keys())

            # Generate placeholders
            placeholders = ", ".join(["%s"] * len(data))

            # Generate complete query
            query = f"""
                INSERT INTO `{table}` ({columns})
                VALUES ({placeholders})
            """

            # Extract values
            values = tuple(data.values())

            cursor.execute(query, values)

            connection.commit()

            print("Data inserted successfully!")

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()


# Create object
db = Database()

# User only provides table name and values
db.insert(
    "customers",
    {
        "name": "Jhon_wick",
        "address": "JPRR"
    }
)


# program 2 --> **************************** Insert_Many... ****************************


import mysql.connector
from mysql.connector import pooling


class Database:

    def __init__(self):

        self.pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            host="localhost",
            user="root",
            password="--",
            database="mydata"
        )

    def insert(self, table, data):

        connection = self.pool.get_connection()
        cursor = None

        try:
            cursor = connection.cursor()

            columns = ", ".join(f"`{col}`" for col in data.keys())
            placeholders = ", ".join(["%s"] * len(data))

            query = f"""
                INSERT INTO `{table}` ({columns})
                VALUES ({placeholders})
            """

            values = tuple(data.values())

            cursor.execute(query, values)

            connection.commit()

            print("Data inserted successfully!")

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()


    def insert_many(self, table, data_list):

        if not data_list:
            print("No data provided!")
            return

        connection = self.pool.get_connection()
        cursor = None

        try:
            cursor = connection.cursor()

            # Get column names from first dictionary
            columns = ", ".join(
                f"`{col}`" for col in data_list[0].keys()
            )

            # Generate placeholders
            placeholders = ", ".join(
                ["%s"] * len(data_list[0])
            )

            # Generate query
            query = f"""
                INSERT INTO `{table}` ({columns})
                VALUES ({placeholders})
            """

            # Convert dictionaries into tuples
            values = [
                tuple(data.values()) for data in data_list
            ]

            # Execute multiple insertions
            cursor.executemany(query, values)

            connection.commit()

            print(f"{cursor.rowcount} records inserted successfully!")

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()


# Create object
db = Database()


# Insert multiple records
db.insert_many(
    "users",
    [
        {
            "name": "John",
            "age": 22,
            "email": "john@gmail.com"
        },
        {
            "name": "Alice",
            "age": 25,
            "email": "alice@gmail.com"
        },
        {
            "name": "Peter",
            "age": 28,
            "email": "peter@gmail.com"
        }
    ]
)