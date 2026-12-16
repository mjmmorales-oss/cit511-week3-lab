"""
models_practice.py
CIT 511 - Week 3 Lab (Part A + Challenge Task: Inheritance)
"""

class Order:
    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    # Method 1: Calculate total cost
    def total(self):
        return self.quantity * self.price

    # Method 2: Enforce business rule (refuse quantity above 10 or below 1)
    def can_order(self):
        return 1 <= self.quantity <= 10

    # Nicely formatted string output
    def __str__(self):
        return (
            f"Order by {self.customer}: {self.quantity}x {self.item} "
            f"@ PHP {self.price:.2f} (Total: PHP {self.total():.2f})"
        )

    # Convert object attributes into a dictionary
    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
            "total": self.total(),
            "can_order": self.can_order(),
        }

# ==========================================
# PART A: 3 Objects in a List + Loop + Rule Test
# ==========================================

orders = [
    Order("Juan Miguel", "Kanto Classic Smash Burger", 2, 149.00),
    Order("Marich", "Double Bacon Smash", 4, 219.00),
    Order("Justine", "Cheesy Fries Combo", 1, 99.00),
]

print("=== PART A: CUSTOMER ORDERS ===")
for order in orders:
    print(f"F-String   -> {order} | Allowed: {order.can_order()}")
    print("Dictionary ->", order.to_dict())
    print("-" * 55)

print("\n=== BUSINESS RULE TEST (MAX 10 ITEMS) ===")
valid_order = Order("Thyron", "Kanto Classic Smash Burger", 5, 149.00)
invalid_order = Order("Alex", "Kanto Classic Smash Burger", 15, 149.00)

for test_order in [valid_order, invalid_order]:
    if test_order.can_order():
        print(
            f"[VALID] {test_order.customer} ordered {test_order.quantity}x "
            f"{test_order.item} -> Accepted! Total: PHP {test_order.total():.2f}"
        )
    else:
        print(
            f"[INVALID] {test_order.customer} tried to order {test_order.quantity}x "
            f"{test_order.item} -> Refused! Maximum allowed quantity is 10."
        )

# ==========================================
# CHALLENGE TASK (Option 1: Inheritance)
# ==========================================

class RushOrder(Order):
    def __init__(self, customer, item, quantity, price, rush_fee=50.00):
        super().__init__(customer, item, quantity, price)
        self.rush_fee = rush_fee

    # Override total() to include the rush fee
    def total(self):
        return super().total() + self.rush_fee

    def __str__(self):
        return (
            f"[RUSH] Order by {self.customer}: {self.quantity}x {self.item} "
            f"@ PHP {self.price:.2f} + PHP {self.rush_fee:.2f} rush fee "
            f"(Total: PHP {self.total():.2f})"
        )

print("\n=== CHALLENGE TASK: INHERITANCE (RushOrder) ===")
rush = RushOrder("Miguel", "Double Bacon Smash", 2, 219.00)
print(rush)
print("Rush Order Dict ->", rush.to_dict())
