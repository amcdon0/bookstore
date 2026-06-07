from models.shopping_cart import ShoppingCart
from services.catalogue_service import CatalogueService
from services.customer_service import CustomerService
from services.order_service import OrderService
from services.customer_service import CustomerService

current_user = None
cart = ShoppingCart()

# Authentication


def login():
    global current_user
    service = CustomerService()
    current_user = service.login_customer()


def register():
    global current_user
    service = CustomerService()
    current_user = service.register_customer()


def logout():
    global current_user, cart
    if current_user:
        print(f"\nGoodbye, {current_user.name}!")
        current_user = None
        cart = ShoppingCart()   # Clear cart on logout
    else:
        print("\nYou are not logged in.")



# Profile


def view_profile():
    service = CustomerService()
    service.view_profile(current_user)


def edit_profile():
    global current_user
    service = CustomerService()
    current_user = service.edit_profile(current_user)



# Catalogue


def display_books():
    service = CatalogueService()
    books = service.get_all_books()
    print("\n" + "=" * 55)
    print("  AVAILABLE BOOKS")
    print("=" * 55)
    if not books:
        print("  No books in catalogue.")
        return
    for book in books:
        print(
            f"  [{book.book_id}]  {book.title:<28} "
            f"by {book.author:<20}  ${book.price:.2f}  "
            f"(Stock: {book.stock})"
        )


def search_books():
    service = CatalogueService()
    search_term = input("\nEnter book title to search: ").strip()
    if not search_term:
        print("[Error] Search term cannot be blank.")
        return
    results = service.search_books(search_term)
    print("\n--- Search Results ---")
    if not results:
        print("No books found.")
        return
    for book in results:
        print(
            f"  [{book.book_id}]  {book.title}  "
            f"by {book.author}  —  ${book.price:.2f}"
        )



# Shopping cart


def add_to_cart():
    """Add a book to the session shopping cart."""
    if not current_user:
        print("\n[Error] You must be logged in to add items to your cart.")
        return

    display_books()
    book_id_input = input("\nEnter Book ID to add: ").strip()
    if not book_id_input:
        print("[Error] Book ID cannot be blank.")
        return

    # Accept both int and string IDs depending on how books.json stores them
    book_id = book_id_input if not book_id_input.isdigit() else int(book_id_input)

    service = CatalogueService()
    book = service.find_book(book_id)
    if not book:
        print("[Error] Book not found.")
        return

    qty_input = input("Quantity: ").strip()
    if not qty_input.isdigit() or int(qty_input) < 1:
        print("[Error] Quantity must be a positive whole number.")
        return

    quantity = int(qty_input)
    if quantity > book.stock:
        print(f"[Error] Only {book.stock} copies available.")
        return

    cart.add_book(book, quantity)
    print(f"\n[Cart] Added {quantity} x '{book.title}' to your cart.")


def view_cart():
    """Display the contents of the session shopping cart."""
    if not current_user:
        print("\n[Error] You must be logged in to view your cart.")
        return

    if not cart.items:
        print("\nYour cart is empty.")
        return

    print("\n" + "=" * 50)
    print("  YOUR SHOPPING CART")
    print("=" * 50)
    for item in cart.items:
        print(
            f"  {item.book.title:<28} "
            f"x{item.quantity}  "
            f"${item.get_total():.2f}"
        )
    print("-" * 50)
    print(f"  {'Subtotal':<35} ${cart.get_total():.2f}")


def remove_from_cart():
    """Remove a book from the session shopping cart."""
    if not current_user:
        print("\n[Error] You must be logged in to modify your cart.")
        return

    if not cart.items:
        print("\nYour cart is empty.")
        return

    view_cart()
    book_id_input = input("\nEnter Book ID to remove: ").strip()
    if not book_id_input:
        print("[Error] Book ID cannot be blank.")
        return

    book_id = book_id_input if not book_id_input.isdigit() else int(book_id_input)
    cart.remove_book(book_id)
    print("[Cart] Item removed.")



# Checkout & orders


def checkout():
    """Convert the cart into a confirmed order."""
    if not current_user:
        print("\n[Error] You must be logged in to checkout.")
        return
    service = OrderService()
    service.checkout(current_user, cart)


def view_order_history():
    """Display all past orders for the logged-in customer."""
    if not current_user:
        print("\n[Error] You must be logged in to view order history.")
        return
    service = OrderService()
    service.view_order_history(current_user)


def view_invoices():
    """Display all invoices for the logged-in customer."""
    if not current_user:
        print("\n[Error] You must be logged in to view invoices.")
        return
    service = OrderService()
    service.view_invoices(current_user)


def track_shipment():
    """Look up the delivery status of an order."""
    if not current_user:
        print("\n[Error] You must be logged in to track a shipment.")
        return
    service = OrderService()
    service.track_shipment(current_user)



# Admin / debug views


def display_customers():
    service = CustomerService()
    customers = service.get_all_customers()
    print("\n--- All Customers ---")
    for customer in customers:
        print(
            f"  {customer.customer_id}  "
            f"{customer.name}  ({customer.email})"
        )


def display_all_orders():
    service = OrderService()
    orders = service.get_all_orders()
    print("\n--- All Orders ---")
    for order in orders:
        print(
            f"  Order #{order.order_id}  "
            f"| Customer: {order.customer_id}  "
            f"| Total: ${order.total:.2f}  "
            f"| Status: {order.status}"
        )



#Menu


def main():
    while True:
        logged_in = current_user is not None
        user_label = f"  Logged in as: {current_user.name}" if logged_in else ""

        print("\n" + "=" * 45)
        print("       FAVOURITE BOOKS — ONLINE STORE")
        if user_label:
            print(user_label)
        print("=" * 45)

        if not logged_in:
            print("  1.  Login")
            print("  2.  Register")
            print("  3.  Browse Books")
            print("  4.  Search Books")
            print("  0.  Exit")
        else:
            print("  -- Catalogue --")
            print("  3.  Browse Books")
            print("  4.  Search Books")
            print("  -- Cart --")
            print("  5.  Add Book to Cart")
            print("  6.  View Cart")
            print("  7.  Remove Item from Cart")
            print("  -- Orders --")
            print("  8.  Checkout")
            print("  9.  Order History")
            print("  10. View Invoices")
            print("  11. Track Shipment")
            print("  -- Account --")
            print("  12. View Profile")
            print("  13. Edit Profile")
            print("  14. Logout")
            print("  -- Admin --")
            print("  15. View All Customers")
            print("  16. View All Orders")
            print("  0.  Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            login()
        elif choice == "2":
            register()
        elif choice == "3":
            display_books()
        elif choice == "4":
            search_books()
        elif choice == "5":
            add_to_cart()
        elif choice == "6":
            view_cart()
        elif choice == "7":
            remove_from_cart()
        elif choice == "8":
            checkout()
        elif choice == "9":
            view_order_history()
        elif choice == "10":
            view_invoices()
        elif choice == "11":
            track_shipment()
        elif choice == "12":
            view_profile()
        elif choice == "13":
            edit_profile()
        elif choice == "14":
            logout()
        elif choice == "15":
            display_customers()
        elif choice == "16":
            display_all_orders()
        else:
            print("[Error] Invalid option. Please try again.")


if __name__ == "__main__":
    main()
