from utils import json, open, handle_errors, load_orders, commit_checkout

class Admin:
    @handle_errors
    def login(self):
        with open('admin.json', 'r') as file:
            admin = json.load(file)
        username = input('Enter admin username: ')
        password = input('Enter admin password: ')
        return username == admin['username'] and password == admin['password']

    @handle_errors
    def show_products(self):
        with open('products.json', 'r') as file:
            products = json.load(file)
        for product in products:
            print(f"ID: {product['id']}\nName: {product['name']}\nPrice: {product['price']}\nQuantity: {product['quantity']}")
            print('-----------------------')

    @handle_errors
    def add_product(self):
        with open('products.json', 'r') as file:
            products = json.load(file)
        previos_product = []
        product_name = input('Enter product name: ')
        product_price = int(input('Enter product price: '))
        product_quantity = int(input('Enter product quantity: '))
        if product_quantity < 0 or product_price <= 0:
            print('Mojodi Ya Qeymat Namotabar Ast')
            return
        for ids in products:
            previos_product.append(ids['id'])
        if not previos_product:
            product_id = 1
        else:
            product_id = max(previos_product) + 1
        new_product = {'id': product_id, 'name': product_name, 'price': product_price, 'quantity': product_quantity}
        products.append(new_product)
        with open('products.json', 'w') as f:
            json.dump(products, f, indent=4)
        print(products)

    @handle_errors
    def delete_product(self):
        with open('products.json', 'r') as file:
            products = json.load(file)
        product_choose_id = int(input('Enter Product Id: '))
        found = False
        for product_ids in products:
            if product_ids['id'] == product_choose_id:
                products.remove(product_ids)
                found = True
                break
        if not found:
            print("Product not found !")
        if found:
            with open('products.json', 'w') as f:
                json.dump(products, f, indent=4)
            print('Your Product  Deleted')

    @handle_errors
    def update_product(self):
        with open('products.json', 'r') as file:
            products = json.load(file)
        found = False
        product_id = int(input('Enter Your Product ID: '))
        for pr_id in products:
            if pr_id['id'] == product_id:
                found = True
                while True:
                    print('1. Update Name\n2. Update Price\n3. Update Quantity\n 0. Back')
                    edit_choice = input('Enter your choice: ')
                    if edit_choice == '1':
                        choose_name = input('Enter Product New Name: ')
                        pr_id['name'] = choose_name
                        with open('products.json', 'w') as f:
                            json.dump(products, f, indent=4)
                    elif edit_choice == '2':
                        choose_price = int(input('Enter Product New Price: '))
                        if choose_price > 0:
                            pr_id['price'] = choose_price
                            with open('products.json', 'w') as f:
                                json.dump(products, f, indent=4)
                        else:
                            print('Price Bayad Az 0 Bishtar Bashad !')
                    elif edit_choice == '3':
                        choose_quantity = int(input('Enter Product New Quantity: '))
                        if choose_quantity >= 0:
                            pr_id['quantity'] = choose_quantity
                            with open('products.json', 'w') as f:
                                json.dump(products, f, indent=4)
                        else:
                            print('Mojodi Bayad 0 Ya Bishtar Bashad !')
                    elif edit_choice == '0':
                        break
                    else:
                        print('Invalid Choice !')
                break
        if not found:
            print('Product not found !')

    @handle_errors
    def show_users(self):
        with open('users.json', 'r') as file:
            users = json.load(file)
        if not users:
            print('No User Found')
        else:
            for user in users:
                print(f"ID: {user['id']}\nUsername: {user['username']}")
                print('-------------')

    @handle_errors
    def show_purchases(self):
        purchases = load_orders()
        if not purchases:
            print('No Purchases Found')
        else:
            for kharid in purchases:
                print(f"ID: {kharid['id']}, User_ID: {kharid['user_id']}")
                for product in kharid['products']:
                    print(f"Product Name: {product['name']}\nProduct Price: {product['price']}\nProduct Quantity: {product['quantity']}")
                    print('-------------------------')
                print(f"Total Price: {kharid['total_price']}\n")

    def run(self):
        if not self.login():
            print("Username or password is incorrect")
            return
        print("Welcome TO Admin Panel")
        while True:
            print('1. Show Products\n2. Add Product\n3. Delete Product\n4. Update Product\n5. Show Users\n6. Show Purchases\n0. Logout')
            admin_choice = input('Enter Your Choice : ')
            if admin_choice == "0":
                print("Az Panel Admin Kharej Shodid")
                break
            actions = {"1": self.show_products, "2": self.add_product, "3": self.delete_product, "4": self.update_product, "5": self.show_users, "6": self.show_purchases}
            if admin_choice in actions:
                actions[admin_choice]()
            else:
                print("Invalid Choice !")
