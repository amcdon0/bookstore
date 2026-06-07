from services.catalogue_service import CatalogueService
from services.customer_service import CustomerService
from services.order_service import OrderService


def login():
    """
    Placeholder for Person 2.
    Replace with AuthenticationService later.
    """
    print("\nLogin module not implemented yet")


def register():
    """
    Placeholder for Person 2.
    Replace with CustomerService registration later.
    """
    print("\nRegistration module not implemented yet")


def display_books():

    service = CatalogueService()

    books = service.get_all_books()

    print("\nAvailable Books\n")

    for book in books:

        print(
            f"{book.book_id}. "
            f"{book.title} "
            f"by {book.author} "
            f"- ${book.price}"
        )


def search_books():

    service = CatalogueService()

    search_term = input(
        "\nEnter book title: "
    )

    results = service.search_books(
        search_term
    )

    print("\nSearch Results\n")

    if not results:
        print("No books found")
        return

    for book in results:

        print(
            f"{book.book_id}. "
            f"{book.title} "
            f"by {book.author} "
            f"- ${book.price}"
        )


def display_customers():

    service = CustomerService()

    customers = service.get_all_customers()

    print("\nCustomers\n")

    for customer in customers:

        print(
            f"{customer.customer_id}. "
            f"{customer.name} "
            f"({customer.email})"
        )


def display_orders():

    service = OrderService()

    orders = service.get_all_orders()

    print("\nOrders\n")

    for order in orders:

        print(
            f"Order #{order.order_id} "
            f"| Customer: {order.customer_id} "
            f"| Total: ${order.total} "
            f"| Status: {order.status}"
        )


def main():

    while True:

        print("\n===== ONLINE BOOKSTORE =====")
        print("1. Login")
        print("2. Register")
        print("3. Browse Books")
        print("4. Search Books")
        print("5. View Customers")
        print("6. View Orders")
        print("7. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            login()

        elif choice == "2":
            register()

        elif choice == "3":
            display_books()

        elif choice == "4":
            search_books()

        elif choice == "5":
            display_customers()

        elif choice == "6":
            display_orders()

        elif choice == "7":
            print("Goodbye")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()