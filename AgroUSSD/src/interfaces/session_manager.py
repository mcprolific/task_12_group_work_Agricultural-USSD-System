from src.interfaces.farmer_menu import FarmerMenu
from src.interfaces.buyer_menu import BuyerMenu


class SessionManager:
    def __init__(self, user):
        self.user = user
        self.current_menu = None

    def run(self):
        while True:
            if self.user.role == "farmer":
                FarmerMenu(self).show()
            elif self.user.role == "buyer":
                BuyerMenu(self).show()
            else:
                print("❌ Unknown role. Ending session.")
                break
            break  # End after first menu for now
