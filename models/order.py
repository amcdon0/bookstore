class Order:
    

    def __init__(
        self,
        order_id,
        customer_id,
        items,
        total,
        status="Pending",
        date=None
    ):
        self.order_id = order_id
        self.customer_id = customer_id
        # items: list of dicts {book_id, title, quantity, unit_price}
        self.items = items if items is not None else []
        self.total = total
        self.status = status
        self.date = date

    def to_dict(self):
        
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "items": self.items,
            "total": self.total,
            "status": self.status,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        
        return cls(
            data["order_id"],
            data["customer_id"],
            data.get("items", []),
            data["total"],
            data.get("status", "Pending"),
            data.get("date")
        )
