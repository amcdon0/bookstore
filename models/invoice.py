class Invoice:
    

    def __init__(
        self,
        invoice_id,
        order_id,
        customer_id,
        items,
        subtotal,
        gst,
        total,
        date=None
    ):
        self.invoice_id = invoice_id
        self.order_id = order_id
        self.customer_id = customer_id
        # items: list of dicts {title, quantity, unit_price, line_total}
        self.items = items if items is not None else []
        self.subtotal = subtotal
        self.gst = gst        # 10 % GST (Australian requirement)
        self.total = total
        self.date = date

    def to_dict(self):
        
        return {
            "invoice_id": self.invoice_id,
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "items": self.items,
            "subtotal": self.subtotal,
            "gst": self.gst,
            "total": self.total,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        
        return cls(
            data["invoice_id"],
            data["order_id"],
            data["customer_id"],
            data.get("items", []),
            data["subtotal"],
            data["gst"],
            data["total"],
            data.get("date")
        )
