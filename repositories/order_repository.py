
from models.order import Order
from models.invoice import Invoice
from models.shipment import Shipment
from utils.json_storage import load_json, save_json


class OrderRepository:
    

    ORDERS_FILE = "data/orders.json"
    INVOICES_FILE = "data/invoices.json"
    SHIPMENTS_FILE = "data/shipments.json"

    
    #Orders
    

    def get_all_orders(self):
        
        raw = load_json(self.ORDERS_FILE)
        return [Order.from_dict(o) for o in raw]

    def add_order(self, order):
        
        raw = load_json(self.ORDERS_FILE)
        raw.append(order.to_dict())
        save_json(self.ORDERS_FILE, raw)

    def find_by_id(self, order_id):
        
        for order in self.get_all_orders():
            if order.order_id == order_id:
                return order
        return None

    def get_orders_by_customer(self, customer_id):
        
        return [
            o for o in self.get_all_orders()
            if o.customer_id == customer_id
        ]

    
    # Invoices
    

    def get_all_invoices(self):
        
        raw = load_json(self.INVOICES_FILE)
        return [Invoice.from_dict(i) for i in raw]

    def add_invoice(self, invoice):
        
        raw = load_json(self.INVOICES_FILE)
        raw.append(invoice.to_dict())
        save_json(self.INVOICES_FILE, raw)

    def find_invoice_by_order(self, order_id):
       
        for inv in self.get_all_invoices():
            if inv.order_id == order_id:
                return inv
        return None

    def get_invoices_by_customer(self, customer_id):
       
        return [
            i for i in self.get_all_invoices()
            if i.customer_id == customer_id
        ]

    
    # Shipments
    

    def get_all_shipments(self):
       
        raw = load_json(self.SHIPMENTS_FILE)
        return [Shipment.from_dict(s) for s in raw]

    def add_shipment(self, shipment):
        
        raw = load_json(self.SHIPMENTS_FILE)
        raw.append(shipment.to_dict())
        save_json(self.SHIPMENTS_FILE, raw)

    def find_shipment_by_order(self, order_id):
       
        for s in self.get_all_shipments():
            if s.order_id == order_id:
                return s
        return None

    def get_shipments_by_customer(self, customer_id):
        
        return [
            s for s in self.get_all_shipments()
            if s.customer_id == customer_id
        ]
