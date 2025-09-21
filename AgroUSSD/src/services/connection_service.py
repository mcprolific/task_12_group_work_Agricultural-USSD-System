
from src.utils.data_handler import load_data, save_data
from src.utils.validators import check_username_exists
from src.services.user_service import UserService

CONNECTIONS_FILE = "data/connections.json"

class ConnectionService:

    @staticmethod
    def connect_buyer_to_farmer(buyer_username):
        users = load_data("data/users.json")
        farmers = [u for u in users if u["role"] == "Farmer"]

        if not farmers:
            print("No farmers available to connect.")
            return

        print("\n--- Farmers List ---")
        for i, f in enumerate(farmers, 1):
            print(f"{i}. {f['fullname']} (username: {f['username']})")

        choice = int(input("Select a farmer to connect (number): "))
        if choice < 1 or choice > len(farmers):
            print("Invalid selection")
            return

        selected_farmer = farmers[choice - 1]

        connections = load_data(CONNECTIONS_FILE)
        # Prevent duplicate connection
        for c in connections:
            if c["buyer_username"] == buyer_username and c["farmer_username"] == selected_farmer["username"]:
                print("You are already connected to this farmer.")
                return

        connections.append({
            "buyer_username": buyer_username,
            "farmer_username": selected_farmer["username"]
        })
        save_data(CONNECTIONS_FILE, connections)
        print(f"✅ Connected to farmer {selected_farmer['fullname']} successfully!")

    @staticmethod
    def view_connections(user):
        connections = load_data(CONNECTIONS_FILE)
        if user["role"] == "Buyer":
            my_connections = [c["farmer_username"] for c in connections if c["buyer_username"] == user["username"]]
            print("\n--- Your Connected Farmers ---")
            if not my_connections:
                print("No connections yet.")
            else:
                for f in my_connections:
                    print(f)
        elif user["role"] == "Farmer":
            my_connections = [c["buyer_username"] for c in connections if c["farmer_username"] == user["username"]]
            print("\n--- Your Connected Buyers ---")
            if not my_connections:
                print("No connections yet.")
            else:
                for b in my_connections:
                    print(b)
