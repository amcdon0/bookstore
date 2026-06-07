class Invoice:

    def __init__(
        self,
        invoice_id,
        order_id,
        total
    ):
        self.invoice_id = invoice_id
        self.order_id = order_id
        self.total = total