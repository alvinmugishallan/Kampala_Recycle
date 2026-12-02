class Reports:
    """Simple summary reports based on the shared Store."""

    def __init__(self, store, inventory):
        self.store = store
        self.inventory = inventory

    def waste_by_category(self):
        result = {}
        for batch in self.store.waste_batches:
            result[batch.category] = result.get(batch.category, 0.0) + batch.weight_kg
        return result

    def total_waste_collected(self):
        return sum(batch.weight_kg for batch in self.store.waste_batches)

    def total_production(self):
        return sum(item.quantity_kg for item in self.store.productions)

    def total_sales_revenue(self):
        return sum(item.total_amount_ugx for item in self.store.sales)

    def stock_report(self):
        return self.inventory.list_stock()
