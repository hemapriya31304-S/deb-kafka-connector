import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()

connect = mysql.connector.connect (
    host=os.getenv('host'),
    port=os.getenv('port'),
    user=os.getenv('user'),
    password=os.getenv('password'),
    database=os.getenv('database'),
    autocommit=True
    )

cur = connect.cursor()


    


cur.execute("INSERT INTO orders (customer_id, status, total_amount) VALUES (%s, %s, %s)",
    (1, "RECEIVED", 150.00)
)
print("inserted id:", cur.lastrowid)