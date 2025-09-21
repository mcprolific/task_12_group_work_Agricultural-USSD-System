from src.services.harvest_service import HarvestService
from src.services.connection_service import ConnectionService

class BuyerMenu:
    @staticmethod
    def show(user):
        while True:
            print("\n--- Buyer Menu ---")
            print("1. View harvests")
            print("2. Connect with a farmer")
            print("3. View my connections")
            print("4. Back")
            print("0. Logout")
            choice = input("Choose option: ")

            if choice == "1":
                HarvestService.view_harvests()
            elif choice == "2":
                ConnectionService.connect_buyer_to_farmer(user["username"])
            elif choice == "3":
                ConnectionService.view_connections(user)
            elif choice == "4":
                break
            elif choice == "0":
                print("Logging out...")
                return
            else:
                print("Invalid choice")
