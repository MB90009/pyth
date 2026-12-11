# this is one step further to 08_PoolClassCSV.py,
# In that we are performing one one by query but here we will do that in one go...using insert_many...

# source GPT --> https://chatgpt.com/c/6b1ac8d3-d234-83e8-8ddb-c48cfaf2961f and  https://chatgpt.com/c/6b1ad892-4b90-83ec-bf7e-da35769624df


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
                CREATE TABLE IF NOT EXISTS users4 (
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
                INSERT INTO users3 ({columns})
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


    def insert_many(self, data_list):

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
                INSERT INTO users4 ({columns})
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

# Create table
db.create_table()

# Read CSV and insert multiple records
with open("data2sorted.csv", "r") as chunks:

    data = csv.reader(chunks)

    next(data)  # Skip header row, if CSV has headers

    data_list = []

    for row in data:

        data_list.append({
            "id": row[0],
            "name": row[1],
            "transaction": row[2],
            "amount": row[3]
        })

    db.insert_many( data_list)
