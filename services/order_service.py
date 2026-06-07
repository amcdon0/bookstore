from repositories.order_repository import OrderRepository


class OrderService:

    def __init__(self):
        self.order_repo = OrderRepository()

    def get_all_orders(self):

        return self.order_repo.get_all_orders()

    def find_order(self, order_id):

        return self.order_repo.find_by_id(order_id)

    def get_customer_orders(self, customer_id):

        return self.order_repo.get_orders_by_customer(
            customer_id
        )

    def create_order(self, order):

        self.order_repo.add_order(order)

        return order