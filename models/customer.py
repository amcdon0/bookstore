class Customer:
    def __init__(
        self,
        customer_id,
        name,
        email,
        address=""
    ):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.address = address

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "address": self.address
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["customer_id"],
            data["name"],
            data["email"],
            data.get("address", "")
        )