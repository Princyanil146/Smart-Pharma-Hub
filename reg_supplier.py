import re
from db import connection_db
from datetime import datetime
def register_supplier():
    db = connection_db()
    cursor = db.cursor()

    # Pharmacy Name
    name = input("Enter Supplier Name: ").strip()

    # Email Validation
    while True:
        email = input("Enter Email (must end with @gmail.com): ").strip()
        if re.match(r"^[\w\.-]+@gmail\.com$", email):
            break
        else:
            print(" Invalid email format. Must end with @gmail.com")

    # Phone Number Validation
    while True:
        phone = input("Enter Contact Number (10 digits): ").strip()
        if re.match(r"^\d{10}$", phone):
            break
        else:
            print(" Invalid phone number. Must be exactly 10 digits.")

    # GSTIN Validation
    while True:
        gstin = input("Enter GSTIN: ").strip()
        if re.match(r"^[0-9A-Z]{15}$", gstin):
            break
        else:
            print(" Invalid GSTIN format. Must be 15 characters (A-Z, 0-9).")

    # Drug License Number Validation
    while True:
        drug_license = input("Enter Drug License Number: ").strip()
        if re.match(r"^\d{2}-\d{3}-\d{6}$", drug_license):
            break
        else:
            print(" Invalid Drug License format. Example: 20-123-456789")

    # License Expiry Date Validation
    while True:
        expiry_date_str = input("Enter License Expiry Date (YYYY-MM-DD): ").strip()
        try:
            expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
            if expiry_date > datetime.now().date():
                break
            else:
                print(" Expiry date must be in the future.")
        except ValueError:
            print(" Invalid date format. Use YYYY-MM-DD.")

   
    # Address
    address = input("Enter Address: ").strip()

    # Password
    password = input("Enter password for your account: ").strip()
    state = input("Enter State: ").strip()

    # Save to database with 'Pending' status for admin approval
    sql = """
        INSERT INTO supplier_details
        (Supplier_Name, Email,Phone, Address,GSTIN, Drug_License_No,Password_Hash,Status,Drug_License_Expiry,State)
        VALUES (%s, %s, %s, %s, %s, %s, %s,%s, %s, %s)
    """
    try:
        cursor.execute(sql, (
            name, email, phone,address, gstin, drug_license,
            password,'pending',expiry_date,state
        ))
        db.commit()
        print("\n Registration successful! Please wait for admin approval before logging in.")
    except Exception  as e:
        print(f" Database Error: {e}")
    finally:
        cursor.close()
        db.close()
