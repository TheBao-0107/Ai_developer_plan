from dataclasses import dataclass


@dataclass
class InventoryItem:
    """Class for keeping track of an item in inventory."""
    name: str
    unit_price: float
    quantity_on_hand: int = 0


# class InventoryItem:
#     def __init__(self, name, unit_price, quantity_on_hand=0):
#         self.name = name
#         self.unit_price = unit_price
#         self.quantity_on_hand = quantity_on_hand


testA = InventoryItem("A", 10.12)
testB = InventoryItem("B", 12.22, 5)

print(f"商品{testA.name}的数量是：{testA.quantity_on_hand}")
print(f"商品{testB.name}的数量是：{testB.quantity_on_hand}")
