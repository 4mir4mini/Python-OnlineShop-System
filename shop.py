from utils import json, open, handle_errors, load_orders, commit_checkout

class Shop:
    def __init__(self, current_user):
        self.current_user = current_user
        self.cart = []

    @handle_errors
    def show_products(self):
        cart = self.cart
        current_user = self.current_user
        with open('products.json', 'r') as file:
            products = json.load(file)
        if not products:
            print('Mahsoli Vojod Nadare')
        else:
            for mahsol in products:
                print(f"ID: {mahsol['id']}\nName: {mahsol['name']}\nPrice: {mahsol['price']}\nTedad: {mahsol['quantity']}")
                if mahsol['quantity'] == 0:
                    print('Out of stock')
                print('-----------------')

    @handle_errors
    def add_to_cart(self):
        cart = self.cart
        current_user = self.current_user
        with open('products.json', 'r') as file:
            products = json.load(file)
        pro_id = int(input('Enter Product Id: '))
        found = False
        if products:
            for pro in products:
                if pro_id == pro['id']:
                    found = True
                    break
            if found:
                pro_tedad = int(input('Tedad Mahsol Mored Nazar Ro Vared Konid : '))
                if 0 < pro_tedad <= pro['quantity']:
                    cart_found = False
                    for carts in cart:
                        if carts['id'] == pro['id']:
                            cart_found = True
                            break
                    if cart_found:
                        total_quantity = carts['quantity'] + pro_tedad
                        if total_quantity <= pro['quantity']:
                            carts['quantity'] = total_quantity
                            print('Mahsol Ba Movafaghyat Ezafe Shod')
                        else:
                            print('Na Mojod')
                    else:
                        cart_product = {'id': pro['id'], 'name': pro['name'], 'price': pro['price'], 'quantity': pro_tedad}
                        cart.append(cart_product)
                        print("Mahsol Ba Movafaghyat Ezafe Shod")
                else:
                    print('In Meghdar Mojod Nist')
            else:
                print('Mahsol Peyda Nashod')
        else:
            print('Mahsoli Mojod Nist')

    @handle_errors
    def show_cart(self):
        cart = self.cart
        current_user = self.current_user
        if not cart:
            print('Sabade Kharid Khali Ast !')
        else:
            total_price = 0
            for item in cart:
                item_total = item['price'] * item['quantity']
                total_price += item_total
                print(f"ID: {item['id']}")
                print(f"Name: {item['name']}")
                print(f"Price: {item['price']:,}")
                print(f"Quantity: {item['quantity']}")
                print(f'Total: {item_total:,}')
                print('----------------------')
            print(f'Total Cart Price: {total_price:,}')

    @handle_errors
    def remove_from_cart(self):
        cart = self.cart
        current_user = self.current_user
        if not cart:
            print('Sabade Kharid Khali Ast !')
        else:
            try:
                remove_id = int(input('Enter Product ID: '))
                found = False
                for item in cart:
                    if item['id'] == remove_id:
                        cart.remove(item)
                        found = True
                        print('Product Removed Successfully !')
                        break
                if not found:
                    print('Product Not Found In Cart !')
            except ValueError:
                print('Please Enter A Valid Number !')

    @handle_errors
    def checkout(self):
        cart = self.cart
        current_user = self.current_user
        if not cart:
            print('Sabade Kharid Khali Ast !')
        else:
            total_price = 0
            for item in cart:
                total_price += item['price'] * item['quantity']
            print(f'Total Price: {total_price:,}')
            confirm = input('Confirm Purchase? (y/n): ').lower().strip()
            if confirm == 'y':
                with open('products.json', 'r') as file:
                    products = json.load(file)
                valid_purchase = True
                for item in cart:
                    product_found = False
                    for pro in products:
                        if item['id'] == pro['id']:
                            product_found = True
                            if item['quantity'] > pro['quantity']:
                                valid_purchase = False
                                print(f"Not Enough Stock: {pro['name']}")
                            break
                    if not product_found:
                        valid_purchase = False
                        print(f"Product Not Found: {item['name']}")
                if valid_purchase:
                    try:
                        orders = load_orders()
                    except FileNotFoundError:
                        orders = []
                    for item in cart:
                        for pro in products:
                            if item['id'] == pro['id']:
                                pro['quantity'] -= item['quantity']
                                break
                    order_products = []
                    for item in cart:
                        order_products.append({'product_id': item['id'], 'name': item['name'], 'price': item['price'], 'quantity': item['quantity']})
                    new_order = {'username': current_user['username'], 'products': order_products, 'total': total_price}
                    orders.append(new_order)
                    new_order["user_id"] = current_user["id"]
                    commit_checkout(products, orders)
                    cart.clear()
                    print('Purchase Successfully Completed !')
                else:
                    print('Purchase Failed !')
            elif confirm == 'n':
                print('Purchase Cancelled !')
            else:
                print('Invalid Choice !')

    @handle_errors
    def purchase_history(self):
        cart = self.cart
        current_user = self.current_user
        try:
            orders = load_orders()
            found = False
            for order in orders:
                if order['username'] == current_user['username']:
                    found = True
                    print('------ Purchase History ------')
                    for item in order['products']:
                        print(f"Product: {item['name']}")
                        print(f"Quantity: {item['quantity']}")
                        print(f"Price: {item['price']:,}")
                        print('----------------------')
                    print(f"Total Price: {order['total']:,}")
                    print('======================')
            if not found:
                print('No Purchase History Found !')
        except FileNotFoundError:
            print('No Purchase History Found !')

    def run(self):
        while True:
            print("Ba Online Shop Khosh Omadid !")
            print("1. Show Products\n2. Add To Cart\n3. Show Cart\n4. Remove From Cart\n5. Checkout\n6. Purchase History\n0. Logout")
            us_choice = input('Enter Your Choice: ')
            if us_choice == "0":
                break
            actions = {"1": self.show_products, "2": self.add_to_cart, "3": self.show_cart, "4": self.remove_from_cart, "5": self.checkout, "6": self.purchase_history}
            if us_choice in actions:
                actions[us_choice]()
            else:
                print("Invalid Choice !")
