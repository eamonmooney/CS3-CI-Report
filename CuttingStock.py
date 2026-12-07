class CuttingStock:

    # Stock and demand are dictionaries where:
    # stock = {length: quantity}
    # demand = {length: quantity}
    def __init__(self, stock, demand):
        self.stock = stock
        self.demand = demand


stock = {50: 100, 80: 175, 100: 250}
demand = {20: 5, 30: 5, 25: 7}
cutting_stock = CuttingStock(stock, demand)

# Initial population of solutions

solution = [
    {"stock": 80,  "pieces": [20, 20, 20, 20]},
    {"stock": 80,  "pieces": [20, 30, 30]},
    {"stock": 100, "pieces": [30, 30, 30]},
    {"stock": 100, "pieces": [25, 25, 25, 25]},
    {"stock": 80,  "pieces": [25, 25, 25]}
]
