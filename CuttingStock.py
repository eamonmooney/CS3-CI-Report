class CuttingStock:

    # Stock and demand are dictionaries where:
    # stock = {length: quantity}
    # demand = {length: quantity}
    def __init__(self, stock, demand):
        self.stock = stock
        self.demand = demand

    # Check if solution is valid based on stock and demand
    def is_valid(self, solution):
        demand_met = {}

        for cut in solution:
            stock_length = cut["stock"]
            pieces = cut["pieces"]

            # Check if stock length is available
            if stock_length not in self.stock:
                return False

            # Check if pieces can be cut from stock length
            total_length = sum(pieces)
            if total_length > stock_length:
                return False

            # Update demand met
            for piece in pieces:
                if piece not in self.demand:
                    return False

                if piece not in demand_met:
                    demand_met[piece] = 0

                demand_met[piece] += 1

        # Check if all of demand has been met
        return demand_met == self.demand

    # Evaluate the fitness of a solution based on total cost of stock used
    def fitness(self, solution):

        # Assigning infinite fitness to invalid solutions
        if not self.is_valid(solution):
            return float('inf')

        # Calculate total purchase cost
        total_cost = 0
        for cut in solution:
            total_cost += self.stock[cut["stock"]]

        return total_cost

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

print(cutting_stock.is_valid(solution))
print(cutting_stock.fitness(solution))