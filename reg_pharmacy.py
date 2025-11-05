import re
from db import connection_db
from datetime import datetime
def register_pharmacy():
    db = connection_db()
    cursor = db.cursor()

    # Pharmacy Name
    name = input("Enter Pharmacy Name: ").strip()

    # Email Validation
    while True:
        email = input("Enter Email (must end with @gmail.com): ").strip()
        if re.match(r"^[\w\.-]+@gmail\.com$", email):
            break
        else:
            print("❌ Invalid email format. Must end with @gmail.com")

    # Phone Number Validation
    while True:
        phone = input("Enter Contact Number (10 digits): ").strip()
        if re.match(r"^\d{10}$", phone):
            break
        else:
            print("❌ Invalid phone number. Must be exactly 10 digits.")

    # GSTIN Validation
    while True:
        gstin = input("Enter GSTIN: ").strip()
        if re.match(r"^[0-9A-Z]{15}$", gstin):
            break
        else:
            print("❌ Invalid GSTIN format. Must be 15 characters (A-Z, 0-9).")

    # Drug License Number Validation
    while True:
        drug_license = input("Enter Drug License Number: ").strip()
        if re.match(r"^\d{2}-\d{3}-\d{6}$", drug_license):
            break
        else:
            print("❌ Invalid Drug License format. Example: 20-123-456789")

    # License Expiry Date Validation
    while True:
        expiry_date_str = input("Enter License Expiry Date (YYYY-MM-DD): ").strip()
        try:
            expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
            if expiry_date > datetime.now().date():
                break
            else:
                print("❌ Expiry date must be in the future.")
        except ValueError:
            print("❌ Invalid date format. Use YYYY-MM-DD.")

    # Owner Name
    owner_name = input("Enter Owner Name: ").strip()

    # Address
    address = input("Enter Address: ").strip()

    # Password
    password = input("Enter password for your account: ").strip()

    # City & State
    city = input("Enter City: ").strip()
    state = input("Enter State: ").strip()
    pincode=input("Enter pincode: ").strip()

    # Save to database with 'Pending' status for admin approval
    sql = """
        INSERT INTO pharmacy_details
        (Pharmacy_Name, Email,Contact_Number, Address,GSTIN, Drug_License_No,Owner_Name,Password_Hash,Status,City,State,Pincode, Drug_License_Expiry)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s)
    """
    try:
        cursor.execute(sql, (
            name, email, phone,address, gstin, drug_license,
            owner_name,password,'pending',city, state,pincode,expiry_date,
        ))
        db.commit()
        print("\n✅ Registration successful! Please wait for admin approval before logging in.")
    except Exception  as e:
        print(f"❌ Database Error: {e}")
    finally:
        cursor.close()
        db.close()
