
from models.customer import Customer
from utils.json_storage import load_json, save_json


class CustomerRepository:

    def __init__(self):
        self.filename = "data/customers.json"

    def get_all_customers(self):

        customers = load_json(self.filename)

        return [
            Customer.from_dict(customer)
            for customer in customers
        ]

    def add_customer(self, customer):

        customers = load_json(self.filename)

        customers.append(
            customer.to_dict()
        )

        save_json(
            self.filename,
            customers
        )

    def find_by_id(self, customer_id):

        customers = self.get_all_customers()

        for customer in customers:
            if customer.customer_id == customer_id:
                return customer

        return None

    def find_by_email(self, email):

        customers = self.get_all_customers()

        for customer in customers:
            if customer.email.lower() == email.lower():
                return customer

        return None
    
    def update_customer(self, updated_customer):
        customers = load_json(self.filename)
        for i, c in enumerate(customers):
            if c["customer_id"] == updated_customer.customer_id:
                customers[i] = updated_customer.to_dict()
                break
        save_json(self.filename, customers)