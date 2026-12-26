import json

while True:
    print("1. Admin\n2. User\n0. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        with open("admin.json", "r") as file:
            admin = json.load(file)

        username = input("Enter admin username: ")
        password = input("Enter admin password: ")

        if username == admin["username"] and password == admin["password"]:
            print("Welcome TO Admin Panel")

            while True:
                print('1. Show Products\n2. Add Product\n3. Delete Product\n4. Update Product\n5. Show Users\n6. Show Purchases\n0. Logout')

                admin_choice = input('Enter Your Choice : ')

                if admin_choice == "0":
                    break

        else:
            print("Username or password is incorrect")
            
    elif choice == "2":
        print("Welcome To User Panel")
        break
    elif choice == "0":
        print("Exit")
        break
    else:
        print("Vorodi Qabel Paziresh Nist !")