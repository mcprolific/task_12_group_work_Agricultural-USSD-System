from .user import User

class Farmer(User):
    def __init__(self, fullname, farm_location, crops, farm_size, years_experience, username, password):
        super().__init__(fullname, username, password, role="Farmer")
        self.farm_location = farm_location
        self.crops = crops
        self.farm_size = farm_size
        self.years_experience = years_experience
