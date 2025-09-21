from src.utils.data_handler import load_data, save_data

HARVESTS_FILE = "data/harvests.json"

class HarvestService:

    @staticmethod
    def add_harvest(farmer_username):
        harvests = load_data(HARVESTS_FILE)
        crop_name = input("Enter crop name: ")
        quantity = input("Enter quantity: ")
        price = input("Enter price per unit: ")

        harvest = {
            "farmer_username": farmer_username,
            "crop_name": crop_name,
            "quantity": quantity,
            "price": price
        }

        harvests.append(harvest)
        save_data(HARVESTS_FILE, harvests)
        print("Harvest added successfully!")

    @staticmethod
    def view_harvests():
        harvests = load_data(HARVESTS_FILE)
        if not harvests:
            print("No harvests available.")
            return []

        print("\n--- Available Harvests ---")
        print(f"{'Farmer':<15} | {'Crop':<15} | {'Quantity':<10} | {'Price/unit':<10}")
        print("-" * 60)
        for h in harvests:
            print(f"{h['farmer_username']:<15} | {h['crop_name']:<15} | {h['quantity']:<10} | {h['price']:<10}")
        return harvests
