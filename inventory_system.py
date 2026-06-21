class FoodBankInventory:
    def __init__(self, initial_stock: int = 0):
        if initial_stock < 0:
            raise ValueError("Initial stock cannot be negative.")
        self._stock = initial_stock

    @property
    def stock(self) -> int:
        return self._stock

    def distribute(self, quantity: int) -> str:
        """
        Handles the business logic for distributing food parcels.
        Returns a success message or raises an exception based on validity.
        """
        if quantity <= 0:
            raise ValueError("Distribution quantity must be greater than zero")

        if quantity > self._stock:
            raise LookupError("Insufficient inventory available")

        self._stock -= quantity
        return f"Successfully distributed {quantity} parcels."
