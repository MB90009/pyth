# Learning source GPT - Python Connection Pooling chat...
# link to direct chat-->  https://chatgpt.com/c/6b18f895-abe0-83e8-b254-a32943d0180e 

# 1.Without connection pool, code
print("Printing Output of 1")
import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Mban@123",
    database = "mydata"
)

mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM customers")

result = mycursor.fetchall()
print(result)


# 2.with connection pool -->
'''
print("Printing Output of 2")
import mysql.connector
from mysql.connector import pooling

db_pool = pooling.MySQLConnectionPool(
    pool_name="mypool",
    pool_size=5,
    host = "localhost",
    user = "root",
    password = "Mban@123",
    database = "mydata"
)

mydb = db_pool.get_connection()

mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM customers")

reuslt = mycursor.fetchall()
for r in result:
    print(r)

mycursor.close()

mydb.close()

'''


# 3.  Here we are performing multiple queries...

'''
print("Printing Output of 3")
import mysql.connector 
from mysql.connector import pooling

dp_pool = pooling.MySQLConnectionPool(
    pool_name="mypool",
    pool_size=5,
    host="localhost",
    user="root",
    password = "Mban@123",
    database="mydata"
)

mydb = dp_pool.get_connection()

mycursor = mydb.cursor()

mycursor.execute("Select * from customers LIMIT 1")
result1 = mycursor.fetchone()
print("One customer :", result1)


mycursor.execute("Select COUNT(*) from customers")
result2 = mycursor.fetchall()
print("Total customer :", result2)

mycursor.close()
mydb.close()

'''

# 4. Here we are starting the connection again after closing it...
print("Printing Output of 4")

import mysql.connector
from mysql.connector import pooling

db_pool = pooling.MySQLConnectionPool(
    pool_name="mypool",
    pool_size=5,
    host="localhost",
    user="root",
    password="Mban@123",
    database="mydata"
)

mydb = db_pool.get_connection()
mycursor = mydb.cursor()

mycursor.execute("SELECT * FROM customers LIMIT 5")
print(mycursor.fetchall())

mycursor.close()
mydb.close()


# Getting a connection again
mydb = db_pool.get_connection()
mycursor = mydb.cursor()

mycursor.execute("SELECT * FROM customers WHERE id > 10")
print(mycursor.fetchall())

# Return connection again
mycursor.close()
mydb.close()