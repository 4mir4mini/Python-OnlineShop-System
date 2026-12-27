from admin import Admin
from user import User
from utils import recover_checkout, json, DataError


def main():
    recover_checkout()
    while True:
        print("1. Admin\n2. User\n0. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            Admin().run()
        elif choice == "2":
            User().run()
        elif choice == "0":
            print("Exit")
            break
        else:
            print("Vorodi Qabel Paziresh Nist !")


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("Exit")
    except (OSError, DataError, json.JSONDecodeError) as error:
        print('Startup failed:', error)
