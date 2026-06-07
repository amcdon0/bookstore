from repositories.customer_repository import CustomerRepository


class CustomerService:

    def __init__(self):
        self.customer_repo = CustomerRepository()

    def get_all_customers(self):

        return self.customer_repo.get_all_customers()

    def find_customer(self, customer_id):

        return self.customer_repo.find_by_id(customer_id)

    def find_customer_by_email(self, email):

        return self.customer_repo.find_by_email(email)

    def register_customer(self, customer):

        existing = self.find_customer_by_email(
            customer.email
        )

        if existing:
            return False

        self.customer_repo.add_customer(
            customer
        )

        return True