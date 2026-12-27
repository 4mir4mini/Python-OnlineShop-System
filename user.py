from utils import json, open, handle_errors, load_orders, commit_checkout

from shop import Shop

class User:
    @handle_errors
    def signup(self):
        with open('users.json', 'r') as file:
            users = json.load(file)
        new_username = input('Enter Your Username: ').strip()
        new_password = input('Enter Your Password: ')
        if new_username and new_password.strip():
            found = False
            for user in users:
                if user['username'] == new_username:
                    found = True
                    break
            if found:
                print('Duplicate Not Allowed !')
            else:
                user_ids = []
                for user_id in users:
                    user_ids.append(user_id['id'])
                if not user_ids:
                    new_user_id = 1
                else:
                    new_user_id = max(user_ids) + 1
                print(new_user_id)
                new_user = {'id': new_user_id, 'username': new_username, 'password': new_password}
                users.append(new_user)
                with open('users.json', 'w') as f:
                    json.dump(users, f, indent=4)
                print('Sabt Nam Takmil Shod')
        else:
            print('Username va password nabayad khali bashe')
            return

    @handle_errors
    def login(self):
        with open('users.json', 'r') as file:
            users = json.load(file)
        login_username = input('Enter username: ').strip()
        login_password = input('Enter password: ')
        if login_username and login_password.strip():
            found = False
            current_user = {}
            for user in users:
                if user['username'] == login_username and user['password'] == login_password:
                    found = True
                    current_user = user
                    break
            if found:
                Shop(current_user).run()
            else:
                print('Username Ya Password Eshtebah Ast Ya Vojod Nadarad')
        else:
            print('Username Ya Password Nemitavanad Khali Bashad')

    def run(self):
        while True:
            print("Welcome To User Panel")
            print("1. Sign Up\n2. Login\n0. Back")
            user_choice = input("Enter Your Choice: ")
            if user_choice == "1":
                self.signup()
            elif user_choice == "2":
                self.login()
            elif user_choice == "0":
                break
            else:
                print("Invalid Choice !")
