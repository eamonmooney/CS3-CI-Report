from CuttingStock import CuttingStock
import random
import copy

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

# Combine cutting activities from two parents
def group_crossover(parent1, parent2):
    offspring = []
    remaining_demand = cutting_stock.demand.copy()

    # Inherit half of Parent 1's activities at random 
    parent1_activities_portion = random.sample(parent1, len(parent1)//2)

    for activity in parent1_activities_portion:
        offspring.append(copy.deepcopy(activity))

        for piece in activity["pieces"]:
            remaining_demand[piece] -= 1

    # Examine Parent 2's activities
    for activity in parent2:
        piece_counts = {}

        # Count amount of each piece in activity
        for piece in activity["pieces"]:
            if piece not in piece_counts:
                piece_counts[piece] = 0

            piece_counts[piece] += 1

        # Assuming the activity can be inherited
        can_inherit = True

        # Check if activity can be inherited against remaining demand
        for piece in piece_counts:
            if piece_counts[piece] > remaining_demand[piece]:
                can_inherit = False
                break

        # Inherit activity if possible
        if can_inherit:
            offspring.append(copy.deepcopy(activity))

            # Update remaining demand
            for piece in activity["pieces"]:
                remaining_demand[piece] -= 1

    # Fulfil any outstanding demand
    if any(remaining_demand.values()):
        additional_activities = cutting_stock.generate_random_feasible_solution(remaining_demand)
        offspring.extend(additional_activities)

    return offspring

# Mutate solution by swapping pieces between cutting activities
def swap_mutation(solution):

    # Check if enough activities to perform mutation
    if len(solution) < 2:
        return solution

    # Randomly select two cutting activities
    activity1, activity2 = random.sample(solution, 2)

    # Randomly select a piece from each activity
    index1 = random.randrange(len(activity1["pieces"]))
    index2 = random.randrange(len(activity2["pieces"]))

    # Retrieve selected pieces
    piece1 = activity1["pieces"][index1]
    piece2 = activity2["pieces"][index2]

    # Calculate activity lengths after proposed swap
    new_length1 = sum(activity1["pieces"]) - piece1 + piece2
    new_length2 = sum(activity2["pieces"]) - piece2 + piece1

    # Check if proposed swap is feasible
    if (activity1["stock"] >= new_length1) and (activity2["stock"] >= new_length2):
        activity1["pieces"][index1] = piece2
        activity2["pieces"][index2] = piece1

    return solution

# Select survivors using elitism
def select_survivors(population, offspring, population_size):
    survivors = []

    # Ensure best individual in population is retained
    best_individual = min(population, key=cutting_stock.fitness)
    survivors.append(best_individual)

    # Sort offspring by fitness
    sorted_offspring = sorted(offspring, key=cutting_stock.fitness)

    # Fill rest of population with best offspring
    for i in range(population_size - 1):
        survivors.append(sorted_offspring[i])

    return survivors

population = initialise_population(population_size)

for individual in population:
    print(cutting_stock.is_valid(individual),
          cutting_stock.fitness(individual))

parents = select_parents(population, 10, 2)

print("Selected parents:")

for parent in parents:
    print(cutting_stock.fitness(parent))

for _ in range(100):
    parent1, parent2 = select_parents(population, 2, 2)

    offspring = group_crossover(parent1, parent2)
    offspring = swap_mutation(offspring)

    print(cutting_stock.is_valid(offspring),
          cutting_stock.fitness(offspring))

offspring_population = []

for _ in range(population_size):
    parent1, parent2 = select_parents(population, 2, 2)

    offspring = group_crossover(parent1, parent2)
    offspring = swap_mutation(offspring)

    offspring_population.append(offspring)

new_population = select_survivors(
    population, offspring_population, population_size
)

print("New population:")

for individual in new_population:
    print(cutting_stock.is_valid(individual),
          cutting_stock.fitness(individual))