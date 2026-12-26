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
                elif admin_choice == "1":
                    with open("products.json", "r") as file:
                        products = json.load(file)

                    for product in products:
                        print(f"ID: {product['id']}\nName: {product['name']}\nPrice: {product['price']}\nQuantity: {product['quantity']}")
                        print('-----------------------')
                elif admin_choice == "2":
                    with open("products.json", "r") as file:
                        products = json.load(file)

                    previos_product = []
                    product_name = input("Enter product name: ")
                    product_price = int(input("Enter product price: "))
                    product_quantity = int(input("Enter product quantity: "))

                    if product_quantity < 0 or product_price <= 0:
                        print("Mojodi Ya Qeymat Namotabar Ast")
                        continue


                    for ids in products:
                        previos_product.append(ids['id'])

                    if not previos_product:
                        product_id = 1
                    else:
                        product_id = max(previos_product) + 1

                    new_product = {
                        "id": product_id,
                        "name": product_name,
                        "price": product_price,
                        "quantity": product_quantity
                    }

                    products.append(new_product)

                    with open("products.json", "w") as f:
                        json.dump(products, f, indent=4)

                    print(products)
                elif admin_choice == "3":
                    with open("products.json", "r") as file:
                        products = json.load(file)

                    product_choose_id = int(input("Enter Product Id: "))


                    found = False
                    for product_ids in products:
                        if product_ids['id'] == product_choose_id:
                            products.remove(product_ids)
                            found = True
                            break

                    if found:
                        with open("products.json", "w") as f:
                            json.dump(products, f, indent=4)

                        print("Your Product  Deleted")
                elif admin_choice == "4":
                    with open("products.json", "r") as file:
                        products = json.load(file)

                    found = False
                    product_id = int(input("Enter Your Product ID: "))

                    for pr_id in products:
                        if pr_id['id'] == product_id:
                            found = True
                            while True: 
                                print('1. Update Name\n2. Update Price\n3. Update Quantity\n 0. Back')
                                edit_choice = input("Enter your choice: ")

                                if edit_choice == "1":
                                    choose_name = input("Enter Product New Name: ")
                                    pr_id["name"] = choose_name

                                    with open("products.json", "w") as f:
                                        json.dump(products, f, indent=4)
                                elif edit_choice == "2":
                                    choose_price = int(input("Enter Product New Price: "))
                                    if choose_price > 0:
                                        pr_id["price"] = choose_price

                                        with open("products.json", "w") as f:
                                            json.dump(products, f, indent=4)
                                    else:
                                        print("Price Bayad Az 0 Bishtar Bashad !")
                                elif edit_choice == "3":
                                    choose_quantity = int(input("Enter Product New Quantity: "))
                                    if choose_quantity >= 0:
                                        pr_id["quantity"] = choose_quantity

                                        with open("products.json", "w") as f:
                                            json.dump(products, f, indent=4)
                                    else:
                                        print("Mojodi Bayad 0 Ya Bishtar Bashad !")
                                elif edit_choice == "0":
                                    break
                                else:
                                    print("Invalid Choice !")
                            break

                    if not found:
                        print("Product not found !")
                elif admin_choice == "5":
                    with open("users.json", "r") as file:
                        users = json.load(file)

                    if not users:
                        print("No User Found")
                    else:
                        for user in users:
                            print(f"ID: {user['id']}\nUsername: {user['username']}")
                            print("-------------")
                elif admin_choice == "6":
                    with open("purchases.json", "r") as file:
                        purchases = json.load(file)

                    if not purchases:
                        print("No Purchases Found")
                    else:
                        for kharid in purchases:
                            print(f'ID: {kharid["id"]}, User_ID: {kharid["user_id"]}')
                            for product in kharid["products"]:
                                print(f'Product Name: {product["name"]}\nProduct Price: {product["price"]}\nProduct Quantity: {product["quantity"]}')
                                print('-------------------------')
                            print(f'Total Price: {kharid["total_price"]}\n')
                elif admin_choice == "0":
                    print("Az Panel Admin Kharej Shodid")
                    break
        else:
            print("Username or password is incorrect")    
    elif choice == "2":
        while True:
            print("Welcome To User Panel")
            print("1. Sign Up\n2. Login\n0. Back")
            user_choice = input("Enter Your Choice: ")

            if user_choice == "1":
                with open("users.json", "r") as file:
                    users = json.load(file)

                new_username = input("Enter Your Username: ").strip()
                new_password = input("Enter Your Password: ")

                if new_username and new_password.strip():
                    found = False
                    for user in users:
                        if user["username"] == new_username:
                            found = True
                            break

                    if found:
                        print("Duplicate Not Allowed !")
                    else:
                        user_ids = []
                        for user_id in users:
                            user_ids.append(user_id["id"])

                        if not user_ids:
                            new_user_id = 1
                        else:
                            new_user_id = max(user_ids) + 1
                        print(new_user_id)

                        new_user = {
                            "id": new_user_id,
                            "username": new_username,
                            "password": new_password
                        }

                        users.append(new_user)

                        with open("users.json", "w") as f:
                            json.dump(users, f, indent=4)

                        print("Sabt Nam Takmil Shod")
                else:
                    print("Username va password nabayad khali bashe")
                    continue
            elif user_choice == "2":
                with open("users.json", "r") as file:
                    users = json.load(file)

                login_username = input("Enter username: ").strip()
                login_password = input("Enter password: ")

                if login_username and login_password.strip():
                    found = False
                    current_user = {}
                    for user in users:
                        if user["username"] == login_username and user["password"] == login_password:
                            found = True
                            current_user = user
                            break

                    if found:
                        cart = []
                        while True:
                            print("Ba Online Shop Khosh Omadid !")
                            print("1. Show Products\n2. Add To Cart\n3. Show Cart\n4. Remove From Cart\n5. Checkout\n6. Purchase History\n0. Logout")
                            us_choice = input('Enter Your Choice: ')
                            if us_choice == "1":
                                with open("products.json", "r") as file:
                                    products = json.load(file)

                                if not products:
                                    print("Mahsoli Vojod Nadare")
                                else:
                                    for mahsol in products:
                                        print(f'ID: {mahsol["id"]}\nName: {mahsol["name"]}\nPrice: {mahsol["price"]}\nTedad: {mahsol["quantity"]}')
                                        print('-----------------')
                            elif us_choice == "2":
                                with open("products.json", "r") as file:
                                    products = json.load(file)

                                pro_id = int(input("Enter Product Id: "))
                                found = False
                                if products:
                                    for pro in products:
                                        if pro_id == pro['id']:
                                            found = True
                                            break
                                    if found:
                                        pro_tedad = int(input("Tedad Mahsol Mored Nazar Ro Vared Konid : "))

                                        if 0 < pro_tedad <= pro["quantity"]:
                                            cart_found = False

                                            for carts in cart:
                                                if carts["id"] == pro["id"]:
                                                    cart_found = True
                                                    break

                                            if cart_found:
                                                total_quantity = carts['quantity'] + pro_tedad
                                                if total_quantity <= pro['quantity']:
                                                    carts['quantity'] = total_quantity
                                                    print("Mahsol Ba Movafaghyat Ezafe Shod")
                                                else:
                                                    print("Na Mojod")
                                            else:
                                                cart_product = {
                                                    "id": pro["id"],
                                                    "name": pro["name"],
                                                    "price": pro["price"],
                                                    "quantity": pro_tedad
                                                }

                                                cart.append(cart_product)
                                        else:
                                            print("In Meghdar Mojod Nist")
                                    else:
                                        print("Mahsol Peyda Nashod")
                                else:
                                    print("Mahsoli Mojod Nist")
                            
                            elif us_choice == "0":
                                break
                    else:
                        print("Username Ya Password Eshtebah Ast Ya Vojod Nadarad")
                else:
                    print("Username Ya Password Nemitavanad Khali Bashad")
            elif user_choice == "0":
                break


    elif choice == "0":
        print("Exit")
        break
    else:
        print("Vorodi Qabel Paziresh Nist !")