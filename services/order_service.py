
import uuid
from datetime import datetime

from models.order import Order
from models.invoice import Invoice
from models.shipment import Shipment
from repositories.order_repository import OrderRepository


# Australian GST rate
GST_RATE = 0.10


class OrderService:
  

    def __init__(self):
        self.order_repo = OrderRepository()

    
    # Checkout
    

    def checkout(self, customer, cart):
       
        #  validate cart 
        if not cart.items:
            print("\n[Error] Your shopping cart is empty.")
            return None

        #  Validate delivery address 
        if not customer.address or not customer.address.strip():
            print("\n[Error] No delivery address on file.")
            print("Please update your profile with a delivery address first.")
            return None

        #  Display cart summary 
        print("\n" + "=" * 45)
        print("           ORDER SUMMARY")
        print("=" * 45)
        for item in cart.items:
            line = item.get_total()
            print(
                f"  {item.book.title:<25} "
                f"x{item.quantity}  "
                f"${line:.2f}"
            )
        print("-" * 45)
        subtotal = cart.get_total()
        gst = round(subtotal * GST_RATE, 2)
        total = round(subtotal + gst, 2)
        print(f"  {'Subtotal':<30} ${subtotal:.2f}")
        print(f"  {'GST (10%)':<30} ${gst:.2f}")
        print(f"  {'TOTAL (AUD)':<30} ${total:.2f}")
        print("=" * 45)
        print(f"\n  Delivering to: {customer.address}")

        #  Confirm 
        confirm = input("\nProceed to payment? (yes/no): ").strip().lower()
        if confirm not in ("yes", "y"):
            print("Checkout cancelled.")
            return None

        #  Simulate payment 
        print("\n[Payment] Processing payment...")
        print("[Payment] Payment successful.")   # Simulated as per spec

        #  Build line-item list for persistence 
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        order_id = str(uuid.uuid4())[:8]

        items_snapshot = [
            {
                "book_id": item.book.book_id,
                "title": item.book.title,
                "quantity": item.quantity,
                "unit_price": item.book.price,
                "line_total": item.get_total()
            }
            for item in cart.items
        ]

        #  Create Order 
        order = Order(
            order_id=order_id,
            customer_id=customer.customer_id,
            items=items_snapshot,
            total=total,
            status="Confirmed",
            date=now
        )
        self.order_repo.add_order(order)

        #  Create Invoice 
        invoice_id = "INV-" + str(uuid.uuid4())[:6].upper()
        invoice = Invoice(
            invoice_id=invoice_id,
            order_id=order_id,
            customer_id=customer.customer_id,
            items=items_snapshot,
            subtotal=subtotal,
            gst=gst,
            total=total,
            date=now
        )
        self.order_repo.add_invoice(invoice)

        # Create Shipment 
        shipment_id = "SHP-" + str(uuid.uuid4())[:6].upper()
        shipment = Shipment(
            shipment_id=shipment_id,
            order_id=order_id,
            customer_id=customer.customer_id,
            delivery_address=customer.address,
            status="Awaiting Dispatch",
            date=now
        )
        self.order_repo.add_shipment(shipment)

        #  Clear cart 
        cart.clear()

        print(f"\n[Success] Order #{order_id} placed successfully!")
        print(f"          Invoice: {invoice_id}")
        print(f"          Shipment: {shipment_id} — {shipment.status}")
        return order, invoice, shipment

    
    # Order queries
   
    def get_all_orders(self):
        """Return all orders in the system (admin view)."""
        return self.order_repo.get_all_orders()

    def find_order(self, order_id):
        """Return a single order by ID, or None."""
        return self.order_repo.find_by_id(order_id)

    def get_customer_orders(self, customer_id):
        """Return all orders for a specific customer."""
        return self.order_repo.get_orders_by_customer(customer_id)

    def view_order_history(self, customer):
        """Print the full order history for the logged-in customer."""
        if not customer:
            print("\n[Error] You must be logged in to view order history.")
            return

        orders = self.get_customer_orders(customer.customer_id)
        if not orders:
            print("\nYou have no past orders.")
            return

        print(f"\n{'=' * 50}")
        print(f"  ORDER HISTORY  —  {customer.name}")
        print(f"{'=' * 50}")
        for order in orders:
            print(
                f"\n  Order #{order.order_id}"
                f"  |  {order.date}"
                f"  |  Status: {order.status}"
            )
            for item in order.items:
                print(
                    f"      {item['title']:<28} "
                    f"x{item['quantity']}  "
                    f"${item['line_total']:.2f}"
                )
            print(f"      {'TOTAL':<35} ${order.total:.2f}")

    
    # Invoice queries
    
    def view_invoices(self, customer):
        """Print all invoices for the logged-in customer."""
        if not customer:
            print("\n[Error] You must be logged in to view invoices.")
            return

        invoices = self.order_repo.get_invoices_by_customer(
            customer.customer_id
        )
        if not invoices:
            print("\nNo invoices found.")
            return

        print(f"\n{'=' * 50}")
        print(f"  INVOICES  —  {customer.name}")
        print(f"{'=' * 50}")
        for inv in invoices:
            print(f"\n  Invoice:  {inv.invoice_id}")
            print(f"  Order:    #{inv.order_id}")
            print(f"  Date:     {inv.date}")
            print(f"  {'-' * 42}")
            for item in inv.items:
                print(
                    f"    {item['title']:<26} "
                    f"x{item['quantity']}  "
                    f"${item['line_total']:.2f}"
                )
            print(f"  {'-' * 42}")
            print(f"    {'Subtotal':<33} ${inv.subtotal:.2f}")
            print(f"    {'GST (10%)':<33} ${inv.gst:.2f}")
            print(f"    {'TOTAL (AUD)':<33} ${inv.total:.2f}")

    
    # Shipment tracking
   
    def track_shipment(self, customer):
       
        if not customer:
            print("\n[Error] You must be logged in to track a shipment.")
            return

        order_id = input("\nEnter Order ID to track: ").strip()
        if not order_id:
            print("[Error] Order ID cannot be blank.")
            return

        # Verify the order belongs to this customer
        order = self.find_order(order_id)
        if not order or order.customer_id != customer.customer_id:
            print("[Error] Order not found or does not belong to your account.")
            return

        shipment = self.order_repo.find_shipment_by_order(order_id)
        if not shipment:
            print("[Error] No shipment record found for that order.")
            return

        print(f"\n{'=' * 45}")
        print("          SHIPMENT TRACKING")
        print(f"{'=' * 45}")
        print(f"  Shipment ID:      {shipment.shipment_id}")
        print(f"  Order ID:         #{shipment.order_id}")
        print(f"  Dispatch Date:    {shipment.date}")
        print(f"  Deliver To:       {shipment.delivery_address}")
        print(f"  Current Status:   {shipment.status}")
        print(f"{'=' * 45}")

    
    # Order creation (raw, used internally or by admin)
    

    def create_order(self, order):
        """Persist a pre-built Order object (backward-compatible helper)."""
        self.order_repo.add_order(order)
        return order
