class Order:

    def __init__(
        self,
        order_id,
        customer_id,
        total,
        status="Pending"
    ):
        self.order_id = order_id
        self.customer_id = customer_id
        self.total = total
        self.status = status

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "total": self.total,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["order_id"],
            data["customer_id"],
            data["total"],
            data["status"]
        )