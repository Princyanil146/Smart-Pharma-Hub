from db import connection_db
import mysql.connector
from datetime import datetime

# DB Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root", 
    database="smart_pharma",
)
cursor = db.cursor()
def show_available_medicines():
    print("\n Available Medicines from All Suppliers:\n")
    cursor.execute("""
        SELECT Supplier_Id, Medicine_Id, Medicine_Name, Category, Batch_No, Quantity, Price_Per_Unit
        FROM supplier_medicines
    """)
    medicines = cursor.fetchall()
    print("{:<12} {:<12} {:<20} {:<15} {:<10} {:<10} {:<10}".format(
        "Supplier_ID", "Medicine_ID", "Medicine_Name", "Category", "Batch", "Qty", "Price"
    ))
    print("-" * 90)
    for med in medicines:
        print("{:<12} {:<12} {:<20} {:<15} {:<10} {:<10} {:<10}".format(*med))


def place_order(pharmacy_id):
    supplier_id = input("Enter Supplier ID: ")
    medicine_id = input("Enter Medicine ID: ")
    quantity = int(input("Enter Quantity to order: "))
    payment_method = input("Enter Payment Method (e.g. UPI, Cash, Card): ")

    cursor.execute("""
        SELECT Quantity, Price_Per_Unit 
        FROM supplier_medicines 
        WHERE Supplier_Id = %s AND Medicine_Id = %s
    """, (supplier_id, medicine_id))
    
    stock = cursor.fetchone()

    if stock is None:
        print(" Invalid Supplier ID or Medicine ID.")
        return

    available_qty, price_per_unit = stock

    if quantity > available_qty:
        print(f" Insufficient stock. Only {available_qty} units available.")
        return

    total_amount = quantity * price_per_unit
    order_date = datetime.now()
    status = 'Pending'

    cursor.execute("""
        INSERT INTO orders (Pharmacy_Id, Supplier_Id, Medicine_Id, Quantity, Total_Amount, Order_Date, Status, Payment_Method)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        pharmacy_id, supplier_id, medicine_id, quantity, total_amount, order_date, status, payment_method
    ))


    new_stock = available_qty - quantity
    cursor.execute("""
        UPDATE supplier_medicines 
        SET Quantity = %s 
        WHERE Supplier_Id = %s AND Medicine_Id = %s
    """, (new_stock, supplier_id, medicine_id))

    db.commit()

    print("Order placed successfully!")
