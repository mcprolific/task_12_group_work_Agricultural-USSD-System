from src.utils.data_handler import load_data, save_data
from src.utils.validators import check_username_exists
from src.models.farmer import Farmer
from src.models.buyer import Buyer

USERS_FILE = "data/users.json"

class UserService:

    @staticmethod
    def register_buyer():
        users = load_data(USERS_FILE)
        fullname = input("Full name: ")
        business_location = input("Business location: ")
        products = input("Products to buy: ")
        capacity = input("Buying capacity (small/medium/bulk): ")
        contact_method = input("Preferred contact (phone/WhatsApp): ")
        username = input("Username: ")
        password = input("Password: ")
        confirm = input("Confirm password: ")

        if password != confirm:
            print("Passwords do not match")
            return

        if check_username_exists(users, username):
            print("Username already exists")
            return

        buyer = Buyer(fullname, business_location, products, capacity, contact_method, username, password)
        users.append(buyer.__dict__)
        save_data(USERS_FILE, users)
        print("Buyer registered successfully!")

    @staticmethod
    def register_farmer():
        users = load_data(USERS_FILE)
        fullname = input("Full name: ")
        farm_location = input("Farm location: ")
        crops = input("Crops grown: ")
        farm_size = input("Farm size: ")
        years_experience = input("Years of experience: ")
        username = input("Username: ")
        password = input("Password: ")
        confirm = input("Confirm password: ")

        if password != confirm:
            print("Passwords do not match")
            return

        if check_username_exists(users, username):
            print("Username already exists")
            return

        farmer = Farmer(fullname, farm_location, crops, farm_size, years_experience, username, password)
        users.append(farmer.__dict__)
        save_data(USERS_FILE, users)
        print("Farmer registered successfully!")

    @staticmethod
    def login(role):
        users = load_data(USERS_FILE)
        username = input("Username: ")
        password = input("Password: ")

        for user in users:
            if user["username"] == username and user["password"] == password and user["role"] == role:
                print(f"Welcome {user['fullname']}! Logged in as {role}.")
                return user
        print("Invalid credentials")
        return None
