# src/models/harvest.py
from dataclasses import dataclass

@dataclass
class Harvest:
    username: str
    crop: str
    quantity: int
    timestamp: str
