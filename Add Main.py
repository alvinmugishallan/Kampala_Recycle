"""Simple command-line demonstration of the Kampala Recycle OOP system."""
from kampala_recycle.store import Store
from kampala_recycle.generator import Generator
from kampala_recycle.collector import Collector
from kampala_recycle.buyer import Buyer
from kampala_recycle.facility import CompostFacility, PlasticRecyclingFacility
from kampala_recycle.waste_batch import WasteBatch
from kampala_recycle.product import Product
from kampala_recycle.production import Production
from kampala_recycle.inventory import Inventory
from kampala_recycle.sale import Sale
from kampala_recycle.reports import Reports


def demo():
    store = Store()

    generator = Generator(1, "Kalerwe Market", "+256700123456", "Kampala", "market")
    collector = Collector(2, "Juma Collections", "+256701123456", "Kampala", "COL-001")
    buyer = Buyer(3, "Green Homes Ltd", "+256702123456", "Kampala", "business")
    compost_site = CompostFacility(4, "Mukono Compost Plant", "+256703123456", "Mukono")
    plastic_site = PlasticRecyclingFacility(5, "Kira Plastic Recyclers", "+256704123456", "Kira")

    store.generators.append(generator)
    store.collectors.append(collector)
    store.buyers.append(buyer)
    store.facilities.extend([compost_site, plastic_site])

    batch = WasteBatch(1, "organic", 500, generator, collector)
    batch.assign_facility(compost_site)
    batch.dispatch()
    batch.mark_received()
    store.waste_batches.append(batch)

    compost = Product(1, "Compost", "organic", 500)
    store.products.append(compost)
    production = Production(1, compost_site, compost, batch, 300)
    store.productions.append(production)

    inventory = Inventory(store)
    sale = Sale(1, buyer, compost, 20, inventory)
    store.sales.append(sale)

    print("\n=== KAMPALA RECYCLE DEMONSTRATION ===")
    print(collector.collect_waste(batch))
    print(compost_site.process_waste(batch))
    print("\n" + sale.generate_receipt())

    reports = Reports(store, inventory)
    print("\nWaste by category:", reports.waste_by_category())
    print("Available stock:", reports.stock_report())
    print(f"Total sales revenue: UGX {reports.total_sales_revenue():,}")


def main():
    while True:
        print("\nKAMPALA RECYCLE MANAGEMENT SYSTEM")
        print("1. Run demonstration")
        print("0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            try:
                demo()
            except (ValueError, NotImplementedError) as error:
                print("Operation failed:", error)
        elif choice == "0":
            print("Thank you for using Kampala Recycle.")
            break
        else:
            print("Please select 1 or 0.")


if __name__ == "__main__":
    main()
