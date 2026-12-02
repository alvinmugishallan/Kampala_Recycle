class Inventory:
    """Calculates stock from production records minus sales records."""

    def __init__(self, store):
        self.store = store

    def get_stock(self, product):
        produced = sum(
            p.quantity_kg for p in self.store.productions if p.product is product
        )
        sold = sum(
            s.quantity_kg for s in self.store.sales if s.product is product
        )
        return max(0.0, produced - sold)

    def list_stock(self):
        return {product.name: self.get_stock(product) for product in self.store.products}
