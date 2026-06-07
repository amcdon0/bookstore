import uuid
from models.customer import Customer
from services.customer_service import CustomerService

class AuthenticationService:
    def __init__(self):
        self.customer_service = CustomerService()

    def register(self):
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

        customer_id = str(uuid.uuid4())[:8]
        new_customer = Customer(customer_id, name, email, password, address)

        success = self.customer_service.register_customer(new_customer)
        if not success:
            print("An account with that email already exists.")
            return None

        print(f"Account created successfully. Welcome, {new_customer.name}!")
        return new_customer

    def login(self):
        print("\n--- Login ---")
        email = input("Email: ").strip()
        password = input("Password: ").strip()

        customer = self.customer_service.find_customer_by_email(email)
        if customer and customer.password == password:
            print(f"Login successful. Welcome back, {customer.name}!")
            return customer

        print("Invalid email or password.")
        return None