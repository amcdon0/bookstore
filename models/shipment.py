# Valid status progression for a shipment.
SHIPMENT_STATUSES = [
    "Awaiting Dispatch",
    "Dispatched",
    "In Transit",
    "Delivered"
]


class Shipment:
    

    def __init__(
        self,
        shipment_id,
        order_id,
        customer_id,
        delivery_address,
        status="Awaiting Dispatch",
        date=None
    ):
        self.shipment_id = shipment_id
        self.order_id = order_id
        self.customer_id = customer_id
        self.delivery_address = delivery_address
        self.status = status
        self.date = date

    def to_dict(self):
        
        return {
            "shipment_id": self.shipment_id,
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "delivery_address": self.delivery_address,
            "status": self.status,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        
        return cls(
            data["shipment_id"],
            data["order_id"],
            data["customer_id"],
            data.get("delivery_address", ""),
            data.get("status", "Awaiting Dispatch"),
            data.get("date")
        )
