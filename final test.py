import logging
import unittest

logging.basicConfig(
    filename="restaurant.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
)

class NotEnoughMoneyError(Exception):
    pass

class EmptyOrderError(Exception):
    pass

class MenuItem:
    def __init__(self, name, price, cooking_time):
        self.name = name
        self.price = price
        self.cooking_time = cooking_time

class Order:
    def __init__(self, items):
        if len(items) == 0: 
            raise EmptyOrderError("The order is empty!")
        self.items = items
        self.total_price = sum(item.price for item in items)
        self.status = "NEW"

    def update_status(self, new_status):
        self.status = new_status
        logging.info(f"Order status has been changed to {new_status}")

class Customer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

    def make_order(self, menu_items):
        logging.info(f"Customer {self.name} places an order")
        return Order(menu_items)

    def pay(self, order):
        if self.money < order.total_price:
            logging.error("Error: not enough money")
            raise NotEnoughMoneyError("You don't have enough money!")
        
        self.money -= order.total_price
        logging.info(f"The order has been paid. Remaining balance for the customer: {self.money}")

class Restaurant:
    def __init__(self, menu):
        self.menu = menu
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)
        logging.info("Order is accepted")

    def process_order(self, order):
        order.update_status("COOKING")
        logging.info("Order is cooking...")
        order.update_status("READY")
        logging.info("Order is ready!")

if __name__ == "__main__":
    try:
        customer = Customer("Nick", 50)
        pizza = MenuItem("Pizza", 30, 5)
        burger = MenuItem("Burger", 20, 3)
        restaurant = Restaurant([pizza, burger])

        print(f"--- Starting order for {customer.name} ---")
        
        order = customer.make_order([pizza, burger])
        print(f"Order created. Total price: {order.total_price}")

        restaurant.add_order(order)
        restaurant.process_order(order)
        print(f"Status after processing: {order.status}")

        customer.pay(order)
        print(f"Payment successful! Money left: {customer.money}")

        print("\n[SUCCESS] Everything is alright! Check 'restaurant.log' for details.")

    except (NotEnoughMoneyError, EmptyOrderError) as e:
        print(f"Error!: {e}")

    print("\n--- Running Unit Tests ---")
    unittest.main()