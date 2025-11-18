from dataclasses import dataclass, asdict
import json


@dataclass
class Address:
    city: str
    street: str
    apartment: str

@dataclass
class OrderItem:
    name: str
    price: float
    quantity: int

@dataclass
class UserOrder:
    user_id: str
    username: str
    address: Address
    items: list[OrderItem]


# Список замовлень
o_list = [
    UserOrder(
        "1111",
        "John",
        Address("New York", "New Str.", "22"),
        [OrderItem("Wheels", 300.0, 4)]
    ),
    UserOrder(
        "2222",
        "Andy",
        Address("New York", "New Str.", "33"),
        [OrderItem("Wheels", 500.0, 8)]
    )
]

# Серіалізація
with open("data.json", "w") as f:
    json.dump([asdict(order) for order in o_list], f, indent=2)

# Десеріалізація
with open("data.json", "r") as f:
    data = json.load(f)

d_list = [
    UserOrder(
        o["user_id"],
        o["username"],
        Address(**o["address"]),
        [OrderItem(**item) for item in o["items"]]
    )
    for o in data
]

# Виведення
for order in d_list:
    print(order)