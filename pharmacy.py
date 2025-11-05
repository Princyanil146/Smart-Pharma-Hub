from reg_pharmacy import register_pharmacy
from login_pharmacy import login_pharmacy
from login_pharmacy import login_pharmacy
from pharmacy_menu import pharmacy_menu
def pharmacy():
    while True: 
     print("\n--Pharmacy--\n")
     print("1.Register")
     print("2.Login")
     print("3.Exit")
     choice=input("Enter your choice : ")
     if choice =='1':
        register_pharmacy()
     elif choice== '2':
         Pharmacy_Id =login_pharmacy()
         if Pharmacy_Id:
             pharmacy_menu(Pharmacy_Id)  
     elif choice=='3':
       print("Exiting the Pharmacy Panel")
       break
     else:
         print("Invalid Option")