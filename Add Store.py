class Store:
    """One shared in-memory collection of all application records."""

    def __init__(self):
        self.generators = []
        self.collectors = []
        self.facilities = []
        self.buyers = []
        self.waste_batches = []
        self.products = []
        self.productions = []
        self.sales = []

    @staticmethod
    def next_id(records, attribute):
        return max((getattr(item, attribute) for item in records), default=0) + 1
