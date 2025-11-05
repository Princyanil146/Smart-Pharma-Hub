import mysql.connector 
def connection_db():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='smart_pharma',
    )