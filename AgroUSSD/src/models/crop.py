# src/models/crop.py
from .product import Product

class Crop(Product):
    def __init__(self, product_id: str, name: str, price: float, season: str = None):
        super().__init__(product_id, name, price)
        self.season = season

    def get_type(self) -> str:
        return "crop"
