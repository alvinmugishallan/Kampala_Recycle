import unittest
from kampala_recycle.store import Store
from kampala_recycle.inventory import Inventory
from kampala_recycle.reports import Reports
from kampala_recycle.product import Product
from kampala_recycle.buyer import Buyer
from kampala_recycle.sale import Sale

class InventoryReportsTests(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.product = Product(1, "Compost", "organic", 5000)
        self.store.products.append(self.product)
        self.inventory = Inventory(self.store)
        self.reports = Reports(self.store, self.inventory)

    def test_stock_is_zero_without_production(self):
        self.assertEqual(self.inventory.get_stock(self.product), 0)

    def test_stock_equals_production_minus_sales(self):
        class ProductionRecord:
            def __init__(self, product, quantity_kg):
                self.product, self.quantity_kg = product, quantity_kg
        self.store.productions.append(ProductionRecord(self.product, 25))
        self.assertEqual(self.inventory.get_stock(self.product), 25)
        sale = Sale(1, Buyer(1, "Buyer", "0700123456", "Kampala"),
                    self.product, 5, self.inventory)
        self.store.sales.append(sale)
        self.assertEqual(self.inventory.get_stock(self.product), 20)

    def test_reports_total_production_and_stock(self):
        class ProductionRecord:
            def __init__(self, product, quantity_kg):
                self.product, self.quantity_kg = product, quantity_kg
        self.store.productions.append(ProductionRecord(self.product, 12))
        self.assertEqual(self.reports.total_production(), 12)
        self.assertEqual(self.reports.stock_report(), {"Compost": 12})

    def test_waste_totals_and_category_report(self):
        class BatchRecord:
            def __init__(self, category, weight_kg):
                self.category, self.weight_kg = category, weight_kg
        self.store.waste_batches.extend([
            BatchRecord("organic", 10), BatchRecord("organic", 5),
            BatchRecord("recyclable", 7)
        ])
        self.assertEqual(self.reports.total_waste_collected(), 22)
        self.assertEqual(self.reports.waste_by_category(),
                         {"organic": 15, "recyclable": 7})

if __name__ == "__main__":
    unittest.main()
