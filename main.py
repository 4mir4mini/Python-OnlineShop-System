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

                    if product_quantity <= 0 or product_price <= 0:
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
                        json.dump(products, f)
                        
                    print(products)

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