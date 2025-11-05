from db import connection_db
from datetime import datetime
# Function to add sold medicine details
def sold_medicines_menu(pharmacy_id):
    while True:
        print("\n--- Sold Medicines Menu ---")
        print("1. Add Sold Medicine")
        print("2. View Sales Report")
        print("3. Back to Dashboard\n")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            sold_medicine(pharmacy_id)
        elif choice == "2":
            view_sold_medicines(pharmacy_id)
        elif choice == "3":
            break
        else:
            print(" Invalid choice. Try again.")

def sold_medicine(pharmacy_id):
    db = connection_db()
    cursor = db.cursor()

    print("\n--- Record Sold Medicine ---\n")
    medicine_id = input("Enter Medicine ID: ")
    qty_sold = int(input("Enter Quantity Sold: "))
    customer_name = input("Enter Customer Name: ")
    customer_phone = input("Enter Customer Phone Number: ")
    sold_date = datetime.now().date()

    try:
        # Check if medicine exists and has enough stock
        cursor.execute("""
            SELECT Quantity, Price_Per_Unit 
            FROM medicine_stock 
            WHERE Pharmacy_Id = %s AND Medicine_Id = %s
        """, (pharmacy_id, medicine_id))
        result = cursor.fetchone()

        if not result:
            print(" Medicine not found in stock.")
            return
        
        current_qty, price_per_unit = result

        if current_qty < qty_sold:
            print(" Not enough stock available.")
            return

        # Insert into sold_medicines table
        sql_insert = """
            INSERT INTO sold_medicines 
            (Pharmacy_Id, Medicine_Id, Customer_Name, Customer_Phone, Quantity_Sold, Sold_Date, Total_Amount)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        total_amount = qty_sold * price_per_unit
        cursor.execute(sql_insert, (
            pharmacy_id, medicine_id, customer_name, customer_phone, qty_sold, sold_date, total_amount
        ))

        # Update stock quantity
        sql_update = """
            UPDATE medicine_stock 
            SET Quantity = Quantity - %s 
            WHERE Pharmacy_Id = %s AND Medicine_Id = %s
        """
        cursor.execute(sql_update, (qty_sold, pharmacy_id, medicine_id))

        db.commit()
        print(f" Sold medicine recorded successfully. Remaining stock updated.")

    except Exception as e:
        db.rollback()
        print(" Error:", e)

    finally:
        cursor.close()
        db.close()
        
def view_sold_medicines(pharmacy_id):
    db = connection_db()
    cursor = db.cursor()

    print("\n--- View Sold Medicines ---")
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    try:
        sql = """
            SELECT Sold_Id, Medicine_Id, Quantity_Sold, Sold_Date, Total_Amount, Customer_Name
            FROM sold_medicines
            WHERE Pharmacy_Id = %s AND DATE(Sold_Date) BETWEEN %s AND %s
            ORDER BY Sold_Date DESC
        """
        cursor.execute(sql, (pharmacy_id, start_date, end_date))
        sales = cursor.fetchall()

        if not sales:
            print(" No sales found for the given period.")
            return
        
        print("\n--- Sales Report ---")
        print(f"{'Sale_ID':<8} {'Medicine_Id':<12} {'Qty':<6} {'Sale_Date':<20} {'Prescription_No':<18} {'Customer_Name':<15}")
        print("-" * 85)

        # Table Rows
        for sale in sales:
            print(f"{sale[0]:<8} {sale[1]:<12} {sale[2]:<6} {str(sale[3]):<20} {str(sale[4]) if sale[4] else 'N/A':<18} {str(sale[5]) if sale[5] else 'N/A':<15}")

    except Exception as e:
        print(" Error fetching sales:", e)

    finally:
        cursor.close()
        db.close()
