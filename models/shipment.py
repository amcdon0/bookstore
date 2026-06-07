class Shipment:

    def __init__(
        self,
        shipment_id,
        order_id,
        status="Awaiting Dispatch"
    ):
        self.shipment_id = shipment_id
        self.order_id = order_id
        self.status = status