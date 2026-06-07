import uuid
from models.customer import Customer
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

    def register_customer(self):
        print("\n--- Register ---")
        name = input("Full name: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        address = input("Address (optional): ").strip()

        if not email:
            print("Email cannot be empty.")
            return None
        if not password:
            print("Password cannot be empty.")
            return None
        if self.find_customer_by_email(email):
            print("An account with that email already exists.")
            return None

        customer_id = str(uuid.uuid4())[:8]
        new_customer = Customer(customer_id, name, email, password, address)
        self.customer_repo.add_customer(new_customer)
        print(f"Account created. Welcome, {new_customer.name}!")
        return new_customer

    def login_customer(self):
        print("\n--- Login ---")
        email = input("Email: ").strip()
        password = input("Password: ").strip()

        customer = self.find_customer_by_email(email)
        if customer and customer.password == password:
            print(f"Welcome back, {customer.name}!")
            return customer

        print("Invalid email or password.")
        return None

    def view_profile(self, customer):
        if not customer:
            print("You are not logged in.")
            return
        print("\n--- Your Profile ---")
        print(f"Name:    {customer.name}")
        print(f"Email:   {customer.email}")
        print(f"Address: {customer.address if customer.address else 'Not provided'}")

    def edit_profile(self, customer):
        if not customer:
            print("You are not logged in.")
            return customer

        print("\n--- Edit Profile ---")
        print("Leave blank to keep current value.\n")

        new_name = input(f"Name [{customer.name}]: ").strip()
        new_email = input(f"Email [{customer.email}]: ").strip()
        new_password = input(f"Password [hidden]: ").strip()
        new_address = input(f"Address [{customer.address}]: ").strip()

        if new_name:
            customer.name = new_name
        if new_email:
            if self.find_customer_by_email(new_email) and new_email != customer.email:
                print("That email is already in use.")
                return customer
            customer.email = new_email
        if new_password:
            customer.password = new_password
        if new_address:
            customer.address = new_address

        self.customer_repo.update_customer(customer)
        print("Profile updated successfully.")
        return customer