import random

class CuttingStock:

    # Stock and demand are dictionaries where:
    # stock = {length: cost}
    # demand = {length: quantity}
    def __init__(self, stock, demand):
        self.stock = stock
        self.demand = demand

        # Check if all demanded piece lengths can fit within available stock
        for piece_length in self.demand:
            if piece_length > max(self.stock):
                raise ValueError("Requested piece length exceeds maximum stock length")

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

    # Generate a random feasible solution
    def generate_random_feasible_solution(self, demand=None):
        solution = []

        if demand is None:
            remaining_demand = self.demand.copy()
        else:
            remaining_demand = demand.copy()

        while any(remaining_demand.values()):
            # Identify stock lengths that can accommodate remaining demand
            available_stock = []

            for stock_length in self.stock:
                for piece_length in remaining_demand:
                    if remaining_demand[piece_length] > 0 and piece_length <= stock_length:
                        available_stock.append(stock_length)
                        break

            # Prevent solution generation when remaining demand cannot be fufilled
            if not available_stock:
                raise ValueError("Remaining demand cannot be fulfilled")

            stock_length = random.choice(available_stock)
            remaining_capacity = stock_length
            pieces = []

            while True:

                # Identify and add remaining pieces that can fit
                available_pieces = []
                for piece_length in remaining_demand:
                    if remaining_demand[piece_length] > 0:
                        if piece_length <= remaining_capacity:
                            available_pieces.append(piece_length)

                # Stop when no remaining pieces can fit
                if not available_pieces:
                    break

                # Randomly select a feasible piece
                piece_length = random.choice(available_pieces)
                pieces.append(piece_length)
                remaining_demand[piece_length] -= 1
                remaining_capacity -= piece_length

            # Add cutting activity to solution
            solution.append({"stock": stock_length, "pieces": pieces})

        return solution

# Testing
if __name__ == "__main__":
    stock = {50: 100, 80: 175, 100: 250}
    demand = {20: 5, 30: 5, 25: 7}
    cutting_stock = CuttingStock(stock, demand)

    # Example solutions for testing

    solution = [
        {"stock": 80,  "pieces": [20, 20, 20, 20]},
        {"stock": 80,  "pieces": [20, 30, 30]},
        {"stock": 100, "pieces": [30, 30, 30]},
        {"stock": 100, "pieces": [25, 25, 25, 25]},
        {"stock": 80,  "pieces": [25, 25, 25]}
    ]

    print(cutting_stock.is_valid(solution))
    print(cutting_stock.fitness(solution))

    for i in range(100):
        solution = cutting_stock.generate_random_feasible_solution()

        print(cutting_stock.is_valid(solution),
            cutting_stock.fitness(solution))