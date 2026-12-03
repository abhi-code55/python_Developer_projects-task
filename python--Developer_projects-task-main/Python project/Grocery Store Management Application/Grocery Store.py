import datetime
class Product:
    def __init__(self, product_id, name, price, stock, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
    def reduce_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            return True
        return False
    def restock(self, quantity):
        self.stock += quantity

class GroceryStore:
    TAX_RATE = 0.05
    DISCOUNT_THRESHOLD = 50.0
    DISCOUNT_RATE = 0.10
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = {}
        self._seed_inventory()
    def _seed_inventory(self):
        items = [
            Product("P101", "Whole Milk (1 gal)", 3.49, 25, "Dairy"),
            Product("P102", "Brown Eggs (Dozen)", 2.99, 40, "Dairy"),
            Product("P103", "Sourdough Bread", 4.25, 15, "Bakery"),
            Product("P104", "Organic Bananas (1 lb)", 0.79, 100, "Produce"),
            Product("P105", "Ground Coffee (12 oz)", 8.99, 20, "Beverages"),
            Product("P106", "Olive Oil (500 ml)", 9.50, 12, "Pantry"),
        ]
        for item in items:
            self.inventory[item.product_id] = item
    def display_inventory(self):
        print(f"\n{'ID':<6} {'Name':<24} {'Category':<12} {'Price ($)':<10} {'Stock'}")
        print("-" * 60)
        for p in self.inventory.values():
            print(f"{p.product_id:<6} {p.name:<24} {p.category:<12} {p.price:<10.2f} {p.stock}")

    def process_checkout(self, cart):
        if not cart:
            print("\nCart is empty.")
            return
        subtotal = 0.0
        print("\n" + "=" * 45)
        print(f"{self.store_name:^45}")
        print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'):^39}")
        print("=" * 45)
        print(f"{'Item':<22} {'Qty':<5} {'Unit':<8} {'Total'}")
        print("-" * 45)
        for prod_id, qty in cart.items():
            product = self.inventory[prod_id]
            line_total = product.price * qty
            subtotal += line_total
            print(f"{product.name[:20]:<22} {qty:<5} ${product.price:<7.2f} ${line_total:.2f}")
        discount = subtotal * self.DISCOUNT_RATE if subtotal >= self.DISCOUNT_THRESHOLD else 0.0
        tax = (subtotal - discount) * self.TAX_RATE
        grand_total = (subtotal - discount) + tax

        print("-" * 45)
        print(f"{'Subtotal:':<35} ${subtotal:.2f}")
        if discount > 0:
            print(f"{'Discount (10% on >$50):':<35} -${discount:.2f}")
        print(f"{'Tax (5%):':<35} ${tax:.2f}")
        print(f"{'Grand Total:':<35} ${grand_total:.2f}")
        print("=" * 45)
        print("Thank you for shopping with us!\n")

def run_store():
    store = GroceryStore("FreshMart Essentials")
    cart = {}

    while True:
        print("\n--- FreshMart Menu ---")
        print("1. View Inventory")
        print("2. Add Item to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            store.display_inventory()
        elif choice == "2"
            store.display_inventory()
            p_id = input("\nEnter Product ID to add: ").strip().upper()
            if p_id not in store.inventory:
                print("Invalid Product ID.")
                continue
            product = store.inventory[p_id]
            try:
                qty = int(input(f"Enter quantity for {product.name} (Available: {product.stock}): "))
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                elif product.reduce_stock(qty):
                    cart[p_id] = cart.get(p_id, 0) + qty
                    print(f"Added {qty}x {product.name} to cart.")
                else:
                    print(f"Insufficient stock. Only {product.stock} left.")
            except ValueError:
                print("Please enter a valid integer.")
        elif choice == "3":
            if not cart:
                print("\nYour cart is empty.")
            else:
                print(f"\n{'Item':<24} {'Quantity':<10} {'Price'}")
                print("-" * 45)
                for pid, qty in cart.items():
                    p = store.inventory[pid]
                    print(f"{p.name:<24} {qty:<10} ${p.price * qty:.2f}")
        elif choice == "4":
            store.process_checkout(cart)
            cart.clear()
            break
        elif choice == "5":
            for pid, qty in cart.items():
                store.inventory[pid].restock(qty)
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please select 1-5.")

if __name__ == "__main__":
    run_store()