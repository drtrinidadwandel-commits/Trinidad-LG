"""Esta clase modela los datos de un usuario"""
# models/user.py
from dataclasses import dataclass

@dataclass
class User:
    fname: str
    lname: str
    age: int
    email: str