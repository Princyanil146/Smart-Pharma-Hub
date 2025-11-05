from db import connection_db
from place_order import place_order
from place_order import show_available_medicines
from sold_medicine import sold_medicines_menu
from datetime import datetime ,date 
def pharmacy_menu(Pharmacy_Id):
    while True:
        print("\n--Pharmacy_Dashboard--\n")
        print("1.View Profile")
        print("2.Check Medicine Stock")
        print("3.Place Orders")
        print("4.View Status of Orders")
        print("5.Keep details of Sold Medicines")
        print("6.File Complaints")
        print("7.Logout")
        
        choice =input ("Enter any choice from (1-5)")
        
        if choice =='1':
            view_profile(Pharmacy_Id)
        elif choice =='2':
           stock_menu(Pharmacy_Id)
        elif choice =='3':
           show_available_medicines()
           place_order(Pharmacy_Id)
        elif choice =='4':
            view_pharmacy_orders(Pharmacy_Id)
        elif choice == '5':
            sold_medicines_menu(Pharmacy_Id)
        elif choice == '6':
            file_complaint(Pharmacy_Id)
        elif choice == '7':
             print("Logout")
             break
        else:
            print("Invalid Option")
        
def view_profile(Pharmacy_Id):
    db=connection_db()
    cursor=db.cursor()
    try:
        sql = """SELECT Pharmacy_Name, Email, Contact_Number, Address, GSTIN, Drug_License_No, Owner_Name, Status,
                 City, State, Drug_License_Expiry 
                 FROM pharmacy_details
                 WHERE Pharmacy_Id = %s"""
        cursor.execute(sql, (Pharmacy_Id,))
        profile = cursor.fetchone()

        if profile:
            print(f"\n-- Pharmacy Profile --\n")
            print(f"1. Pharmacy_Name    : {profile[0]}")
            print(f"2. Email            : {profile[1]}")
            print(f"3. Phone Number     : {profile[2]}")
            print(f"4. Address          : {profile[3]}")
            print(f"5. GSTIN            : {profile[4]}")
            print(f"6. Drug_License_No  : {profile[5]}")
            print(f"7. Owner_Name       : {profile[6]}")
            print(f"8. Status           : {profile[7]}")
            print(f"9. City             : {profile[8]}")
            print(f"10. State           : {profile[9]}")
            print(f"11. License_Expiry  : {profile[10]}")

            # ✅ Check license validity
            expiry_date = profile[10]
            if expiry_date:
                if expiry_date >= date.today():
                    print(f" License Status: Valid until {expiry_date}")
                else:
                    print(f" License Status: EXPIRED on {expiry_date}")
            else:
                print(" License Expiry Date not available")

            choice = input("\nDo you want to edit your profile? (y/n): ").strip().lower()
            if choice == 'y':
                # ❌ Exclude GSTIN and Drug_License_No from editing
                editable_fields = {
                    "1": "Pharmacy_Name",
                    "2": "Email",
                    "3": "Contact_Number",
                    "4": "Address",
                    "7": "Owner_Name",
                    "8": "Status",
                    "9": "City",
                    "10": "State",
                    "11": "Drug_License_Expiry"
                }

                field_choice = input("Enter the number of the field to edit: ").strip()
                if field_choice in editable_fields:
                    new_value = input(f"Enter new value for {editable_fields[field_choice]}: ").strip()
                    # If editing expiry date, check validity
                    if editable_fields[field_choice] == "Drug_License_Expiry":
                        try:
                            new_expiry = datetime.strptime(new_value, "%Y-%m-%d").date()
                            if new_expiry < date.today():
                                print("Error: License expiry date cannot be in the past.")
                                return
                        except ValueError:
                            print(" Invalid date format. Use YYYY-MM-DD.")
                            return
                    
                    update_sql = f"UPDATE pharmacy_details SET {editable_fields[field_choice]} = %s WHERE Pharmacy_Id = %s"
                    cursor.execute(update_sql, (new_value, Pharmacy_Id))
                    db.commit()
                    print(f"{editable_fields[field_choice]} updated successfully!")
                else:
                    print("Invalid field choice.")

        else:
            print("Pharmacy Profile Not Found")

    except Exception as e:
        print("Error", e)
    finally:
        cursor.close()
        db.close()

          
def stock_menu(pharmacy_id):
    while True:
        print("\n--- Pharmacy Stock Management ---")
        print("1. View Stock")
        print("2. Add Medicine")
        print("3. Update Medicine")
        print("4. Remove Medicine")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            view_stock(pharmacy_id)
        elif choice == "2":
            add_medicine(pharmacy_id)
        elif choice == "3":
            update_medicine(pharmacy_id)
        elif choice == "4":
            remove_medicine(pharmacy_id)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


def view_stock(pharmacy_id):
    db = connection_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT Medicine_Id, Pharmacy_Id, Medicine_Name, Batch_No, Expiry_Date, Quantity, Price_Per_Unit, Category, Prescription_Required
        FROM medicine_stock
        WHERE Pharmacy_Id = %s
    """, (pharmacy_id,))
    medicines = cursor.fetchall()

    print("\nCurrent Medicine Stock:\n")
    print("{:<12} {:<20} {:<15} {:<12} {:<12} {:<10} {:<15} {:<15}".format(
        "Medicine_ID", "Medicine_Name", "Batch", "Expiry_Date", "Qty", "Price", "Category", "Prescription"
    ))
    print("-" * 110)

    for med in medicines:
        # Replace None with "N/A"
        med_id = med[0] if med[0] is not None else "N/A"
        name = med[2] if med[2] is not None else "N/A"
        batch = med[3] if med[3] is not None else "N/A"
        expiry = str(med[4]) if med[4] is not None else "N/A"
        qty = med[5] if med[5] is not None else "N/A"
        price = med[6] if med[6] is not None else "N/A"
        category = med[7] if med[7] is not None else "N/A"
        prescription = med[8] if med[8] is not None else "N/A"

        print("{:<12} {:<20} {:<15} {:<12} {:<12} {:<10} {:<15} {:<15}".format(
            med_id, name, batch, expiry, qty, price, category, prescription
        ))

    cursor.close()
    db.close()


def add_medicine(pharmacy_id):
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
    prescription = input("Does this medicine require a prescription? (Yes/No): ").strip().capitalize()
    if prescription not in ["Yes", "No"]:
        prescription = "No"  


    sql = """
        INSERT INTO medicine_stock (Pharmacy_Id, Medicine_Name, Batch_No, Category, Expiry_Date, Quantity, Price_Per_Unit,Prescription_Required)
        VALUES (%s, %s, %s, %s, %s, %s, %s,%s)
    """
    try:
        cursor.execute(sql, (pharmacy_id, medicine_name, batch_no, category, expiry_date, quantity, price,prescription))
        db.commit()
        print(" Medicine added successfully.")
    except Exception as e:
        print(" Database Error:", e)
    finally:
        cursor.close()
        db.close()

def update_medicine(pharmacy_id):
    db = connection_db()
    cursor = db.cursor()

    print("\n--- Update Medicine ---")
    medicine_id = input("Enter Medicine ID to update: ")

    try:
        # Check if medicine exists
        cursor.execute("""
            SELECT Medicine_Name, Batch_No, Expiry_Date, Quantity, Price_Per_Unit, Category, Prescription_Required
            FROM medicine_stock
            WHERE Pharmacy_Id = %s AND Medicine_Id = %s
        """, (pharmacy_id, medicine_id))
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
        print(f"7. Prescription Required : {medicine[6]}")

        choice = input("\nEnter the number of the field you want to update: ")

        # Mapping fields
        fields = {
            "1": "Medicine_Name",
            "2": "Batch_No",
            "3": "Expiry_Date",
            "4": "Quantity",
            "5": "Price_Per_Unit",
            "6": "Category",
            "7": "Prescription_Required"
        }

        if choice not in fields:
            print(" Invalid choice.")
            return

        new_value = input(f"Enter new value for {fields[choice]}: ")

        # Convert integer fields properly
        if choice == "4":  # Quantity
            new_value = int(new_value)
        elif choice == "5":  # Price
            new_value = float(new_value)
        elif choice == "7":  # Prescription Required
            new_value = new_value.lower() in ["yes", "y", "true", "1"]

        sql = f"UPDATE medicine_stock SET {fields[choice]} = %s WHERE Pharmacy_Id = %s AND Medicine_Id = %s"
        cursor.execute(sql, (new_value, pharmacy_id, medicine_id))
        db.commit()

        print(f" {fields[choice]} updated successfully.")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()

def remove_medicine(pharmacy_id):
    db=connection_db()
    cursor=db.cursor()
    med_id = int(input("Enter Medicine ID to remove: "))
    
    query = "DELETE FROM medicine_stock WHERE Pharmacy_Id = %s AND Medicine_Id = %s"
    cursor.execute(query, (pharmacy_id, med_id))
    db.commit()
    print("Medicine removed successfully.")

    cursor.close()
    db.close()
    
def file_complaint(Pharmacy_Id):
    db = connection_db()
    cursor = db.cursor()

    supplier_id = input("Enter Supplier ID you want to complain about: ").strip()
    complaint_text = input("Enter your complaint: ").strip()

    try:
        sql = """INSERT INTO complaints (Pharmacy_Id, Supplier_Id, Complaint_Text)
                 VALUES (%s, %s, %s)"""
        cursor.execute(sql, (Pharmacy_Id, supplier_id, complaint_text))
        db.commit()
        print(" Your complaint has been submitted and is awaiting admin review.")
    except Exception as e:
        print(" Error submitting complaint:", e)
    finally:
        cursor.close()
        db.close()

def view_pharmacy_orders(Pharmacy_Id):
    db = connection_db()
    cursor = db.cursor()

    try:
        cursor.execute("""
            SELECT 
                o.Order_Id,
                o.Medicine_Id,
                o.Quantity,
                o.Total_Amount,
                o.Order_Date,
                o.Status,
                o.Payment_Method,
                s.Supplier_Id,
                s.Supplier_Name,
                s.Phone,
                s.Email,
                s.Address
            FROM orders o
            JOIN supplier_details s ON o.Supplier_Id = s.Supplier_Id
            WHERE o.Pharmacy_Id = %s
            ORDER BY o.Order_Date DESC
        """, (Pharmacy_Id,))

        orders = cursor.fetchall()

        if not orders:
            print("\n📭 No orders found.\n")
            return

        print("\n Orders placed by your pharmacy:\n")
        for order in orders:
            print("Order ID     :", order[0])
            print("Medicine ID  :", order[1])
            print("Quantity     :", order[2])
            print("Total Amount :", order[3])
            print("Order Date   :", order[4])
            print("Status       :", order[5])   # ✅ Pharmacy always sees live status
            print("Payment Mode :", order[6])
            print("Supplier ID  :", order[7])
            print("Supplier Name:", order[8])
            print("Phone No   :", order[9])
            print(" Email     :", order[10])
            print(" Address   :", order[11])
            print("-" * 80)

    except Exception as e:
        print(" Error fetching orders:", e)

    finally:
        cursor.close()
        db.close()


