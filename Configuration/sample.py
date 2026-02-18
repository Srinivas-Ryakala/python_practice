import pyodbc
from dotenv import load_dotenv
import os

load_dotenv()

server=os.getenv("DB_HOST")
database=os.getenv("DB_NAME")
auth_type=os.getenv("AUTH_TYPE")

if auth_type=="windows":
    conn=("Driver={ODBC Driver 17 for SQL Server};"
    "Server=COGNINE-L93\\SQLEXPRESS;"
    "Database=db313;"
    "Trusted_Connection=yes;")

    try:
        connection=pyodbc.connect(conn)
        cursor=connection.cursor()

        cursor.execute("select * from [dbo].[Employees]")
    except Exception as e:
      print("Connection error:", e)
