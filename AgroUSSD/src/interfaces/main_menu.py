from src.services.user_service import UserService
from src.interfaces.buyer_menu import BuyerMenu
from src.interfaces.farmer_menu import FarmerMenu

class MainMenu:
    @staticmethod
    def show():
        while True:
            print("\n=== AgroUSSD Main Menu ===")
            print("1. Login")
            print("2. Register")
            print("0. Exit")
            choice = input("Choose option: ")

            if choice == "1":
                print("\nLogin as: \n1. Buyer \n2. Farmer \n0. Back")
                c = input("Choose: ")
                if c == "1":
                    user = UserService.login("Buyer")
                    if user:
                        BuyerMenu.show(user)
                elif c == "2":
                    user = UserService.login("Farmer")
                    if user:
                        FarmerMenu.show(user)

            elif choice == "2":
                print("\nRegister as: \n1. Buyer \n2. Farmer \n0. Back")
                c = input("Choose: ")
                if c == "1":
                    UserService.register_buyer()
                elif c == "2":
                    UserService.register_farmer()

            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice")
