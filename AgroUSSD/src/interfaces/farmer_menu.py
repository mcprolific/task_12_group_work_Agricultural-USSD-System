from src.services.harvest_service import HarvestService

class FarmerMenu:
    @staticmethod
    def show(user):
        while True:
            print("\n--- Farmer Menu ---")
            print("1. Add harvest")
            print("2. View my harvests")
            print("3. View connected buyers")
            print("4. Back")
            print("0. Logout")
            choice = input("Choose option: ")

            if choice == "1":
                HarvestService.add_harvest(user["username"])
            elif choice == "2":
                harvests = HarvestService.view_harvests()
                my_harvests = [h for h in harvests if h["farmer_username"] == user["username"]]
                if not my_harvests:
                    print("You have no harvests yet.")
                else:
                    print("\n--- My Harvests ---")
                    print(f"{'Crop':<15} | {'Quantity':<10} | {'Price/unit':<10}")
                    print("-" * 40)
                    for h in my_harvests:
                        print(f"{h['crop_name']:<15} | {h['quantity']:<10} | {h['price']:<10}")
            elif choice == "3":
                from src.services.connection_service import ConnectionService
                ConnectionService.view_connections(user)
            elif choice == "4":
                break
            elif choice == "0":
                print("Logging out...")
                return
            else:
                print("Invalid choice")
