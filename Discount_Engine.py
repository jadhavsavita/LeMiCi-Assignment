class Rule:
    """Base class for all discount rules."""
    def apply(self, order):
        return 0, "No Discount"


class NewCustomerRule(Rule):
    def apply(self, order):
        if order["customerType"].upper() == "NEW":
            discount = order["orderTotal"] * 0.10
            return discount, "Rule 1: New Customer 10% Discount"
        return 0, "No Discount"


class LargeOrderRule(Rule):
    def apply(self, order):
        if order["orderTotal"] > 10000:
            return 500, "Rule 2: Flat ₹500 Discount for orders > ₹10,000"
        return 0, "No Discount"


class WednesdayRule(Rule):
    def apply(self, order):
        if order["dayOfWeek"].upper() == "WEDNESDAY":
            discount = order["orderTotal"] * 0.05
            return discount, "Rule 3: Wednesday 5% Discount"
        return 0, "No Discount"


class DiscountEngine:
    """Applies rules in priority order: Rule 1 > Rule 2 > Rule 3"""
    def __init__(self):
        self.rules = [NewCustomerRule(), LargeOrderRule(), WednesdayRule()]

    def calculate_discount(self, order):
        for rule in self.rules:
            discount, message = rule.apply(order)
            if discount > 0:
                return discount, message
        return 0, "No Discount"


def main():
    print("=== Business Rules Discount Engine ===")

    customerType = input("Enter customer type (NEW / REGULAR / PREMIUM): ").strip()
    dayOfWeek = input("Enter day of week (e.g., MONDAY, WEDNESDAY): ").strip().upper()
    
    num_items = int(input("Enter number of items: "))
    items = []
    total = 0

    for i in range(num_items):
        print(f"Item {i+1}:")
        productId = input("  Product ID: ").strip()
        category = input("  Category: ").strip()
        price = float(input("  Price (₹): "))
        items.append({"productId": productId, "category": category, "price": price})
        total += price

    order = {
        "customerType": customerType,
        "items": items,
        "orderTotal": total,
        "dayOfWeek": dayOfWeek
    }

    engine = DiscountEngine()
    discount, message = engine.calculate_discount(order)
    final_amount = total - discount

    print("\n===  ORDER SUMMARY ===")
    print(f"Customer Type: {customerType}")
    print(f"Day of Week: {dayOfWeek}")
    print(f"Order Total: ₹{total:.2f}")
    print(f"Applied Discount Rule: {message}")
    print(f"Discount: ₹{discount:.2f}")
    print(f"Final Payable Amount: ₹{final_amount:.2f}")
    print("===========================")


if __name__ == "__main__":
    main()
