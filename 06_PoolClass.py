# Learning source GPT - Python Connection Pooling class chat...
# link to direct chat-->  https://chatgpt.com/mbc/6b192111-d32c-83ee-a989-9c0814fabb9906 --> Corrupted :)

# 1.Here we are makiing a class of connection pool and then the object of that class is going to accesn the python connection pool and run its query...
'''
print("Printind the output of 1")

import mysql.connector
from mysql.connector import pooling

class Database:
    def __init__(self):
        self.pool= pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            host = "localhost",
            user = "root",
            password = "--",
            database="mydata"
        )

    def execute_query(self, query):
        connection = self.pool.get_connection()
        cursor = connection.cursor()

        cursor.execute(query)

        connection.commit()

        cursor.close()
        connection.close()

db = Database()
result = db.execute_query("Insert into customers(name , address) Values ('Johnn', 'USA')")

'''


''' here we have done some stuff with our own... like running select instead of insert an this will come in the later/next part , first we are going to handle the basic insert(whcih insert into the table) and then able to manage the select, delete, update and all...toh pahle ye krlo...

# db = Database()

# result = db.execute_query("Select * from customers LIMIT 1", fetch="one")
# print("One customer :", result)


# db = Database()                       # creates the object (and the connection pool)
# result = db.execute_query( "SELECT * FROM customers LIMIT 1", fetch="one" )       # calls the method on that object


# print(result)    

'''

# 2. Now we are performing SELECT, UPDATE and DELETE statements, which also return output or for which we want to see the output...
print("Printing output of 2")

import mysql.connector
from mysql.connector import pooling

class Database:

    def __init__(self, **kwargs):

        self.pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            host="localhost",
            user="root",
            password="--",
            database="mydata"
        )

    def execute_query(self, query, params=None):

        connection = self.pool.get_connection() 
        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(query, params)

            # Check whether the query returns rows
            if cursor.with_rows:
                return cursor.fetchall()

            # Save changes for INSERT, UPDATE, DELETE etc.
            connection.commit()

            return cursor.rowcount

        except Exception:
            connection.rollback() # we returned the connection via rollback and raise...
            raise                 # raise the error occured and stopped the program immediately...

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()

# Create one object
db = Database()

# INSERT
db.execute_query(
    "INSERT INTO customers (name, address) VALUES (%s, %s)",
    ( "Mike", "Suits")
)

# SELECT
result = db.execute_query("SELECT * FROM customers")
print(result)

# UPDATE
db.execute_query(
    "UPDATE customers SET name = %s WHERE id = %s",
    ("Alex Updated", 15)
)

result1 = db.execute_query("SELECT * FROM customers")
print("UPDTAE-->",result1)

# DELETE
db.execute_query(
    "DELETE FROM customers WHERE id = %s",
    (18,)
)

result2 = db.execute_query("SELECT * FROM customers")
print("DELETE-->",result2)







