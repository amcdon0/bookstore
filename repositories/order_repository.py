from models.order import Order
from utils.json_storage import load_json, save_json


class OrderRepository:

    def __init__(self):
        self.filename = "data/orders.json"

    def get_all_orders(self):

        orders = load_json(self.filename)

        return [
            Order.from_dict(order)
            for order in orders
        ]

    def add_order(self, order):

        orders = load_json(self.filename)

        orders.append(
            order.to_dict()
        )

        save_json(
            self.filename,
            orders
        )

    def find_by_id(self, order_id):

        orders = self.get_all_orders()

        for order in orders:
            if order.order_id == order_id:
                return order

        return None

    def get_orders_by_customer(self, customer_id):

        orders = self.get_all_orders()

        return [
            order
            for order in orders
            if order.customer_id == customer_id
        ]