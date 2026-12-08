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

# Select parents using tournament selection
def select_parents(population, number_of_parents, tournament_size):
    parents = []

    for _ in range(number_of_parents):
        tournament = random.sample(population, tournament_size)

        best_individual = min(tournament, key=cutting_stock.fitness)

        parents.append(best_individual)
    return parents

population = initialise_population(population_size)

for individual in population:
    print(cutting_stock.is_valid(individual),
          cutting_stock.fitness(individual))

parents = select_parents(population, 10, 2)

print("Selected parents:")

for parent in parents:
    print(cutting_stock.fitness(parent))