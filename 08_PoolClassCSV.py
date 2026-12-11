# Learning source GPT - Add insert_many method to Database Code and MYSQL data truncation error chat...
# Link--> https://chatgpt.com/mbc/6b1ac8d3-d234-83e8-8ddb-c48cfaf2961mbf and https://chatgpt.com/mbc/6b1ad892-4b90-83ec-bf7e-da35769624dmbf -->Corrupted :)

import mysql.connector
from mysql.connector import pooling
import csv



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

     # Create table
    def create_table(self):

        connection = self.pool.get_connection()
        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                CREATE TABLE IF NOT EXISTS users2 (
                    id INT,
                    name VARCHAR(150),
                    transaction VARCHAR(50),
                    amount INT
                )
            """

            cursor.execute(query)
            connection.commit()

            print("Table created successfully!")

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            connection.close()


    def insert(self, data):

        connection = self.pool.get_connection()
        cursor = None

        try:
            cursor = connection.cursor()

            columns = ", ".join(f"`{col}`" for col in data.keys())
            placeholders = ", ".join(["%s"] * len(data))

            query = f"""
                INSERT INTO users2 ({columns})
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

db.create_table()

# Inserting CSV records
with open("data2.csv","r") as chunks:
    data = csv.reader(chunks)
    next(data)

    for row in data:
        db.insert(
            
            {
                "id" : row[0],
                "name": row[1],
                "transaction": row[2],
                "amount": row[3]
            }
            
        )