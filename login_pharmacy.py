from pharmacy_menu import pharmacy_menu
import re
from db import connection_db
def login_pharmacy():
    db = connection_db()
    cursor = db.cursor()

    while True:
        print("\n-- Pharmacy Login --\n")
        email = input("Email: ").strip()
        if re.match(r"^[\w\.-]+@gmail\.com$", email):
            break
        else:
            print("❌ Invalid email format. Must end with @gmail.com")

    password = input("Password: ").strip()

    try:
        sql = """
            SELECT Pharmacy_Id, Pharmacy_Name
            FROM pharmacy_details
            WHERE Email = %s AND Password_Hash = %s AND Status = 'Approved'
        """
        data = (email, password)
        cursor.execute(sql, data)
        result = cursor.fetchone()

        if result:
            Pharmacy_Id, Pharmacy_Name = result
            print(f"\n✅ Login Successful! Welcome {Pharmacy_Name}.\n")
            return Pharmacy_Id
        else:
            print("❌ Invalid credentials or account not approved.")
            return None

    except Exception as e:
        print("\n❌ Error:", e)
        return None

    finally:
        cursor.close()
        db.close()
