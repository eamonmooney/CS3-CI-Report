from CuttingStock import CuttingStock
import random

stock = {50: 100, 80: 175, 100: 250}
demand = {20: 5, 30: 5, 25: 7}

cutting_stock = CuttingStock(stock, demand)

population_size = 10

def initialise_population(population_size):
    population = []
    for _ in range(population_size):
        solution = cutting_stock.generate_random_feasible_solution()
        population.append(solution)
    return population

population = initialise_population(population_size)

for individual in population:
    print(cutting_stock.is_valid(individual),
          cutting_stock.fitness(individual))

    