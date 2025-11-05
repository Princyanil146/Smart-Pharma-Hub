from admin import admin_menu
from pharmacy import pharmacy
from supplier import supplier
def main():
  while True:
       print("--Smart--Pharma--Hub")
       print("1.Admin")
       print("2.Pharmacy")
       print("3.Supplier")
       print("4.Exit")
       choice=input("Enter your choice : ")
       if choice == '1':
         admin_menu()
       elif choice=='2':
         pharmacy()
       elif choice=='3':
           supplier()
       elif choice == '4':
          print("Exiting system GoodBye!!")
          break
       else:
          print("Invalid option")
if __name__ =='__main__':
    main()
    
    
         
        