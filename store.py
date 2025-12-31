"""Store module for Best Buy store management system."""


class Store:
    """Represents a store that manages a collection of products."""

    def __init__(self, products):
        """
        Initialize a Store instance.

        Args:
            products: List of Product instances
        """
        self.products = products

    def add_product(self, product):
        """
        Add a product to the store.

        Args:
            product: Product instance to add
        """
        self.products.append(product)

    def remove_product(self, product):
        """
        Remove a product from the store.

        Args:
            product: Product instance to remove
        """
        self.products.remove(product)

    def get_total_quantity(self):
        """
        Calculate the total quantity of all products in the store.

        Returns:
            int: Total quantity of all products
        """
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self):
        """
        Get all active products in the store.

        Returns:
            list: List of active Product instances
        """
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list):
        """
        Process an order for multiple products.

        Args:
            shopping_list: List of tuples (Product, quantity)

        Returns:
            float: Total price for the entire order

        Raises:
            ValueError: If any product has insufficient stock
        """
        total_price = 0.0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return total_price
