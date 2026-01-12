"""Product module for Best Buy store management system."""


class Product:
    """Represents a product in the store with name, price, quantity, and active status."""

    def __init__(self, name, price, quantity):
        """
        Initialize a Product instance.

        Args:
            name: Product name (must not be empty)
            price: Product price (must be greater than 0)
            quantity: Product quantity (must be >= 0)

        Raises:
            ValueError: If name is empty, price <= 0, or quantity < 0
        """
        if not name:
            raise ValueError("Name cannot be empty")
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self):
        """
        Get the current quantity of the product.

        Returns:
            int: Current quantity
        """
        return self.quantity

    def set_quantity(self, quantity):
        """
        Set the quantity of the product.

        Args:
            quantity: New quantity value

        Raises:
            ValueError: If quantity is negative

        Note:
            Deactivates product if quantity becomes 0
        """
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        """
        Check if the product is active.

        Returns:
            bool: True if product is active, False otherwise
        """
        return self.active

    def activate(self):
        """Activate the product."""
        self.active = True

    def deactivate(self):
        """Deactivate the product."""
        self.active = False

    def show(self):
        """
        Get a string representation of the product.

        Returns:
            str: Formatted string with product details
        """
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}"

    def buy(self, quantity):
        """
        Purchase a specified quantity of the product.

        Args:
            quantity: Amount to purchase

        Returns:
            float: Total price for the purchase

        Raises:
            ValueError: If product is inactive, quantity is invalid, or exceeds available stock
        """
        if not self.is_active():
            raise ValueError("Product is out of stock")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity > self.quantity:
            raise ValueError("Insufficient stock available")

        total_price = quantity * self.price
        self.set_quantity(self.quantity - quantity)
        return total_price
