from db import connection_db
from login_supplier import login_supplier
from reg_supplier import register_supplier
from  datetime import datetime,date
def supplier():
    while True: 
     print("\n--Supplier--\n")
     print("1.Register")
     print("2.Login")
     print("3.Exit\n")
     choice=input("Enter your choice : ")
     if choice =='1':
        register_supplier()
     elif choice== '2':
         supplier_id = login_supplier()
         if supplier_id:
            supplier_menu(supplier_id)  
     elif choice=='3':
       print("Exiting the Supplier Panel")
       break
     else:
         print("Invalid Option")

def supplier_menu(Supplier_Id):
    while True:
        print("\n--Supplier_Dashboard--\n")
        print("1.View Profile")
        print("2.Supplier Stock Hub")
        print("3.view Orders")
        print("4.view Complaints")
        print("5.Logout")
        
        choice =input ("Enter any choice from (1-5)")
        
        if choice =='1':
          view_profile(Supplier_Id)
        elif choice =='2':
          stock_menu(Supplier_Id)
        elif choice =='3':
           manage_orders(Supplier_Id)
        elif choice =='4':
            view_complaints(Supplier_Id) 
        elif choice == '5':
            print("Logout")
            break
        else:
            print("Invalid Option")
from datetime import date, datetime

def view_profile(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()
    try:
        sql = """SELECT Supplier_Name, Email, Phone, Address, GSTIN, Drug_License_No,
                        Password_Hash, Status, State, Drug_License_Expiry
                 FROM Supplier_details
                 WHERE Supplier_Id = %s"""
        cursor.execute(sql, (Supplier_Id,))
        profile = cursor.fetchone()

        if profile:
            print(f"\n-- Supplier Profile --\n")
            print(f"1. Supplier_Name    : {profile[0]}")
            print(f"2. Email            : {profile[1]}")
            print(f"3. Phone Number     : {profile[2]}")
            print(f"4. Address          : {profile[3]}")
            print(f"5. GSTIN            : {profile[4]}")
            print(f"6. Drug_License_No  : {profile[5]}")
            print(f"7. Password         : {profile[6]}")
            print(f"8. Status           : {profile[7]}")
            print(f"9. State            : {profile[8]}")
            print(f"10. Drug_Expiry     : {profile[9]}")

            # ✅ Check license validity
            expiry_date = profile[9]
            if expiry_date:
                if expiry_date >= date.today():
                    print(f"✅ License Status: Valid until {expiry_date}")
                else:
                    print(f"⚠️ License Status: EXPIRED on {expiry_date}")
            else:
                print("⚠️ License Expiry Date not available")

            choice = input("\nDo you want to edit your profile? (y/n): ").strip().lower()
            if choice == 'y':
                # ❌ Exclude GSTIN and Drug_License_No from editing
                editable_fields = {
                    "1": "Supplier_Name",
                    "2": "Email",
                    "3": "Phone",
                    "4": "Address",
                    "7": "Password_Hash",
                    "8": "Status",
                    "9": "State",
                    "10": "Drug_License_Expiry"
                }

                field_choice = input("Enter the number of the field to edit: ").strip()
                if field_choice in editable_fields:
                    new_value = input(f"Enter new value for {editable_fields[field_choice]}: ").strip()

                    # If editing expiry date, check validity
                    if editable_fields[field_choice] == "Drug_License_Expiry":
                        try:
                            new_expiry = datetime.strptime(new_value, "%Y-%m-%d").date()
                            if new_expiry < date.today():
                                print("❌ Error: License expiry date cannot be in the past.")
                                return
                        except ValueError:
                            print("❌ Invalid date format. Use YYYY-MM-DD.")
                            return
                    
                    update_sql = f"UPDATE Supplier_details SET {editable_fields[field_choice]} = %s WHERE Supplier_Id = %s"
                    cursor.execute(update_sql, (new_value, Supplier_Id))
                    db.commit()
                    print(f"{editable_fields[field_choice]} updated successfully!")
                else:
                    print("Invalid field choice.")

        else:
            print("Supplier Profile Not Found")

    except Exception as e:
        print("Error", e)
    finally:
        cursor.close()
        db.close()

def stock_menu(Supplier_Id):
    while True:
        print("\n--- Supplier Stock Management ---")
        print("1. View Stock")
        print("2. Add Medicine")
        print("3. Update Medicine")
        print("4. Remove Medicine")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            view_stock(Supplier_Id)
        elif choice == "2":
            add_medicine(Supplier_Id)
        elif choice == "3":
            update_medicine(Supplier_Id)
        elif choice == "4":
            remove_medicine(Supplier_Id)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")
def view_stock(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT Medicine_Id, Medicine_Name, Category, Batch_No, Quantity, Price_Per_Unit, Expiry_Date
        FROM supplier_medicines
        WHERE Supplier_Id = %s
    """, (Supplier_Id,))
    medicines = cursor.fetchall()

    print("\nCurrent Medicine Stock:\n")
    print("{:<12} {:<20} {:<15} {:<12} {:<12} {:<10} {:<15}".format(
        "Medicine_ID", "Medicine_Name", "Category", "Batch", "Qty", "Price", "Expiry"
    ))
    print("-" * 110)

    for med in medicines:
        med_id   = med[0] if med[0] is not None else "N/A"
        name     = med[1] if med[1] is not None else "N/A"
        category = med[2] if med[2] is not None else "N/A"
        batch    = med[3] if med[3] is not None else "N/A"
        qty      = med[4] if med[4] is not None else "N/A"
        price    = med[5] if med[5] is not None else "N/A"
        expiry   = str(med[6]) if med[6] is not None else "N/A"

        print("{:<12} {:<20} {:<15} {:<12} {:<12} {:<10} {:<15}".format(
            med_id, name, category, batch, qty, price, expiry
        ))

    cursor.close()
    db.close()


def add_medicine(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()

    medicine_name = input("Enter Medicine Name: ").strip()
    batch_no = input("Enter Batch Number: ").strip()
    category = input("Enter Category: ").strip()

    while True:
        expiry_str = input("Enter Expiry Date (YYYY-MM-DD): ").strip()
        try:
            expiry_date = datetime.strptime(expiry_str, "%Y-%m-%d").date()
            if expiry_date > datetime.now().date():
                break
            else:
                print(" Expiry date must be in the future.")
        except ValueError:
            print(" Invalid date format. Use YYYY-MM-DD.")

    quantity = int(input("Enter Quantity: ").strip())
    price = float(input("Enter Price Per Unit: ").strip())
   
    sql = """
        INSERT INTO supplier_medicines (Supplier_Id, Medicine_Name,Category, Batch_No,Quantity,Price_Per_Unit, Expiry_Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    try:
        cursor.execute(sql, (Supplier_Id, medicine_name, category,batch_no, quantity, price,expiry_date))
        db.commit()
        print(" Medicine added successfully.")
    except Exception as e:
        print(" Database Error:", e)
    finally:
        cursor.close()
        db.close()
def update_medicine(supplier_id):
    db = connection_db()
    cursor = db.cursor()

    print("\n--- Update Medicine ---")
    medicine_id = input("Enter Medicine ID to update: ")

    try:
        # Check if medicine exists
        cursor.execute("""
            SELECT Medicine_Name, Batch_No, Expiry_Date, Quantity, Price_Per_Unit, Category
            FROM supplier_medicines
            WHERE Supplier_Id = %s AND Medicine_Id = %s
        """, (supplier_id, medicine_id))
        medicine = cursor.fetchone()

        if not medicine:
            print(" Medicine not found.")
            return

        print("\nCurrent Medicine Details:")
        print(f"1. Medicine Name         : {medicine[0]}")
        print(f"2. Batch No              : {medicine[1]}")
        print(f"3. Expiry Date           : {medicine[2]}")
        print(f"4. Quantity              : {medicine[3]}")
        print(f"5. Price per Unit        : {medicine[4]}")
        print(f"6. Category              : {medicine[5]}")

        choice = input("\nEnter the number of the field you want to update: ")

        # Mapping fields
        fields = {
            "1": "Medicine_Name",
            "2": "Batch_No",
            "3": "Expiry_Date",
            "4": "Quantity",
            "5": "Price_Per_Unit",
            "6": "Category",
        }

        if choice not in fields:
            print(" Invalid choice.")
            return

        new_value = input(f"Enter new value for {fields[choice]}: ")

        # Convert integer/float fields properly
        if choice == "4":  # Quantity
            new_value = int(new_value)
        elif choice == "5":  # Price
            new_value = float(new_value)

        sql = f"UPDATE supplier_medicines SET {fields[choice]} = %s WHERE Supplier_Id = %s AND Medicine_Id = %s"
        cursor.execute(sql, (new_value, supplier_id, medicine_id))
        db.commit()

        print(f"✅ {fields[choice]} updated successfully.")

    except Exception as e:
        db.rollback()
        print(" Error:", e)

    finally:
        cursor.close()
        db.close()

def remove_medicine(supplier_id):
    db=connection_db()
    cursor=db.cursor()
    med_id = int(input("Enter Medicine ID to remove: "))
    
    query = "DELETE FROM supplier_medicines WHERE Supplier_Id = %s AND Medicine_Id = %s"
    cursor.execute(query, (supplier_id, med_id))
    db.commit()
    print("Medicine removed successfully.")

    cursor.close()
    db.close()
    
def file_complaint(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()

    try:
        # Show list of pharmacies
        cursor.execute("SELECT Pharmacy_Id, Pharmacy_Name FROM pharmacy_details WHERE Status= 'Approved'")
        pharmacies = cursor.fetchall()

        print("\n--- Registered Pharmacies ---")
        for p in pharmacies:
            print(f"Pharmacy ID: {p[0]} | Name: {p[1]}")

        # Take input
        pharmacy_id = input("\nEnter Pharmacy ID you want to complain about: ").strip()
        complaint_text = input("Enter your complaint: ").strip()

        sql = """INSERT INTO complaints (Pharmacy_Id, Supplier_Id, Complaint_Text)
                 VALUES (%s, %s, %s)"""
        cursor.execute(sql, (pharmacy_id, Supplier_Id, complaint_text))
        db.commit()

        print(" Your complaint has been submitted and is awaiting admin review.")

    except Exception as e:
        print(" Error submitting complaint:", e)

    finally:
        cursor.close()
        db.close()
def view_complaints(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()

    try:
        # Fetch approved complaints related to this supplier
        cursor.execute("""
            SELECT 
                c.Complaint_Id, c.Complaint_Text, c.Complaint_Date,
                p.Pharmacy_Id, p.Pharmacy_Name, p.Contact_Number, p.Address, p.Email
            FROM complaints c
            JOIN pharmacy_details p ON c.Pharmacy_Id = p.Pharmacy_Id
            WHERE c.Supplier_Id = %s AND c.Status = 'Approved'
            ORDER BY c.Complaint_Date DESC
        """, (Supplier_Id,))

        complaints = cursor.fetchall()

        if not complaints:
            print(" No approved complaints against you yet.")
            return

        print("\n--- Approved Complaints from Pharmacies ---\n")
        print("{:<12} {:<40} {:<20} {:<15} {:<20} {:<15}".format(
            "Complaint_ID", "Complaint_Text", "Created_At", 
            "Pharmacy_ID", "Pharmacy_Name", "Contact_No"
        ))
        print("-" * 130)

        for c in complaints:
            print("{:<12} {:<40} {:<25} {:<12} {:<20} {:<15}".format(
                c[0], c[1][:37] + "..." if len(c[1]) > 40 else c[1], 
                str(c[2]), c[3], c[4], c[5]
            ))
            print(f"    Address: {c[6]}")
            print(f"    Email  : {c[7]}")
            print("-" * 130)

    except Exception as e:
        print(" Error fetching complaints:", e)

    finally:
        cursor.close()
        db.close()
def manage_orders(Supplier_Id):
    db = connection_db()
    cursor = db.cursor()

    try:
        # Fetch orders with pharmacy details
        cursor.execute("""
            SELECT 
                o.Order_Id, o.Medicine_Id, o.Quantity, o.Total_Amount, 
                o.Order_Date, o.Status, o.Payment_Method,
                p.Pharmacy_Id, p.Pharmacy_Name, p.Contact_Number, p.Address, p.Email
            FROM orders o
            JOIN pharmacy_details p ON o.Pharmacy_Id = p.Pharmacy_Id
            WHERE o.Supplier_Id = %s
            ORDER BY o.Order_Date DESC
        """, (Supplier_Id,))
        
        orders = cursor.fetchall()

        if not orders:
            print(" No orders found for this supplier.")
            return

        print("\n--- Orders Received ---\n")
        print("{:<10} {:<12} {:<8} {:<12} {:<20} {:<10} {:<15} {:<12} {:<20} {:<15}".format(
            "Order_ID", "Medicine_ID", "Qty", "Total_Amt", "Order_Date", "Status",
            "Pay_Method", "Pharmacy_ID", "Pharmacy_Name", "Contact_No"
        ))
        print("-" * 140)

        for o in orders:
            print("{:<10} {:<12} {:<8} {:<12} {:<20} {:<10} {:<15} {:<12} {:<20} {:<15}".format(
                o[0], o[1], o[2], o[3], str(o[4]), o[5], o[6],
                o[7], o[8], o[9]
            ))
            print(f"    Address: {o[10]}")
            print(f"    Email  : {o[11]}")
            print("-" * 140)

        # Ask if supplier wants to update an order
        choice = input("\nDo you want to update the status of an order? (yes/no): ").strip().lower()
        if choice != "yes":
            return

        order_id = input("Enter the Order ID to update: ").strip()

        # Fetch current order details (to restore stock if cancelled)
        cursor.execute("""
            SELECT Medicine_Id, Quantity, Status
            FROM orders
            WHERE Order_Id = %s AND Supplier_Id = %s
        """, (order_id, Supplier_Id))
        order = cursor.fetchone()

        if not order:
            print("❌ Order not found.")
            return

        medicine_id, qty, current_status = order

        # Choose new status
        print("\nSelect new status:")
        print("1. Shipped")
        print("2. Delivered")
        print("3. Cancelled")
        new_choice = input("Enter choice: ").strip()

        status_map = {
            "1": "Shipped",
            "2": "Delivered",
            "3": "Cancelled"
        }

        if new_choice not in status_map:
            print(" Invalid status choice.")
            return

        new_status = status_map[new_choice]

        # If cancelling, restore stock
        if new_status == "Cancelled" and current_status != "Cancelled":
            cursor.execute("""
                UPDATE supplier_medicines
                SET Quantity = Quantity + %s
                WHERE Supplier_Id = %s AND Medicine_Id = %s
            """, (qty, Supplier_Id, medicine_id))
            print(f"🔄 Restored {qty} units back to stock for Medicine ID {medicine_id}")

        # Update order status
        cursor.execute("""
            UPDATE orders 
            SET Status = %s 
            WHERE Order_Id = %s AND Supplier_Id = %s
        """, (new_status, order_id, Supplier_Id))
        db.commit()

        print(f"✅ Order {order_id} status updated to '{new_status}'.")

    except Exception as e:
        print(" Error managing orders:", e)
        db.rollback()

    finally:
        cursor.close()
        db.close()


