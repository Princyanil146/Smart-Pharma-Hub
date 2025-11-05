from db import connection_db
import re
def login_supplier():
    db=connection_db()
    cursor=db.cursor() 
    print("\n-- Supplier Login --\n")
    
    # Validate Email
    while True:
        email = input("Enter Email (must end with @gmail.com): ").strip()
        if re.match(r"^[\w\.-]+@gmail\.com$", email):
            break
        else:
            print(" Invalid email format. Must end with @gmail.com")
    
    password = input("Password: ")

    try:
        sql = """
            SELECT Supplier_Id, Supplier_Name 
            FROM Supplier_details 
            WHERE Email = %s AND Password_Hash = %s AND Status = 'Approved'
        """
        data = (email, password)
        cursor.execute(sql, data)
        result = cursor.fetchone()

        if result:
            supplier_id, supplier_name = result
            print(f"\n Login Successful! Welcome {supplier_name}\n")
            return supplier_id
        else:
            print(" Invalid Credentials or Supplier Not Approved.")
            return None

    except Exception as e:
        print("\n Error:", e)
        return None

    finally:
        cursor.close()
        db.close()
