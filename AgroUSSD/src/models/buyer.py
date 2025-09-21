from .user import User

class Buyer(User):
    def __init__(self, fullname, business_location, products, capacity, contact_method, username, password):
        super().__init__(fullname, username, password, role="Buyer")
        self.business_location = business_location
        self.products = products
        self.capacity = capacity
        self.contact_method = contact_method
