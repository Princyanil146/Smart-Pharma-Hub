def admin_menu():
    while True:
       print(" --Admin Panel-- ")
       print("1.View pharmacy registrations")
       print("2.View supplier Registrations")
       print("3.Ensure pharmacies attach prescriptions")
       print("4.view Reports")
       print("5.Logout")
       choice =input("Choose your choice : ")
       if choice =='1':
        verify_pharmacy()
       elif choice == '2':
        verify_supplier()
       elif choice == '3':
        prescriptions()
       elif choice == '4':
        view_reports()
       elif choice == '5':
           print("Logging out of Admin Panel")
           break
       else:
        print("invaid option")
def verify_pharmacy():
        print("verifying pharmacies")
def verify_supplier():
        print("verifying suppliers")
def prescriptions():
        print("View all prescriptions are correct")
def view_reports():
        print("view reports")
        
        
    