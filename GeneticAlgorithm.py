from CuttingStock import CuttingStock
import random
import copy
import time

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

# Improve solution through cost-aware stock replacement
def cost_aware_local_search(solution):

    for activity in solution:

        required_length = sum(activity["pieces"])

        current_stock = activity["stock"]
        current_cost = cutting_stock.stock[current_stock]

        best_stock = current_stock
        best_cost = current_cost

        # Examine alternative stock lengths
        for stock_length in cutting_stock.stock:

            stock_cost = cutting_stock.stock[stock_length]

            # Check if there is any alternative stock that is feasible and cheaper
            if stock_length >= required_length and stock_cost < best_cost:
                best_stock = stock_length
                best_cost = stock_cost

        # Replace stock with cheapest feasible alternative
        activity["stock"] = best_stock

    return solution

# Improve solution through merging activities to reduce cost
def merge_activities(solution):
    while True:
        merged = False

        for i in range(len(solution)):
            for j in range(i + 1, len(solution)):
                activity1 = solution[i]
                activity2 = solution[j]

                combined_pieces = activity1["pieces"] + activity2["pieces"]
                combined_length = sum(combined_pieces)

                # Calculate combined cost of both activities
                original_cost = cutting_stock.stock[activity1["stock"]] + cutting_stock.stock[activity2["stock"]]

                # Find the cheapest stock that fits the combined pieces
                best_stock = None
                best_cost = float("inf")
                for stock_length in cutting_stock.stock:
                    stock_cost = cutting_stock.stock[stock_length]
                    if stock_length >= combined_length and stock_cost < best_cost:
                        best_stock = stock_length
                        best_cost = stock_cost

                # Merge only when a stock costs less than both activities
                if best_stock is not None and best_cost < original_cost:
                    activity1["stock"] = best_stock
                    activity1["pieces"] = combined_pieces
                    solution.pop(j)
                    merged = True
                    break

            if merged:
                break

        if not merged:
            break

    return solution

def genetic_algorithm(population_size, tournament_size, mutation_probability, time_limit, local_search=False, activity_merging=False):

    start_time = time.time()
    population = initialise_population(population_size)
    generations = 0

    while time.time() - start_time < time_limit:
        offspring_population = []

        for _ in range(population_size):
            parent1, parent2 = select_parents(population, 2, tournament_size)

            offspring = group_crossover(parent1, parent2)
            if random.random() < mutation_probability:
                offspring = swap_mutation(offspring)

            # The Novel Additions:
            # Cost Aware Local search 
            # Merge activities to reduce cost
            if local_search:
                offspring = cost_aware_local_search(offspring)
            if activity_merging:
                offspring = merge_activities(offspring)

            offspring_population.append(offspring)

        population = select_survivors(
            population, offspring_population, population_size
        )

        generations += 1

    best_solution = min(population, key=cutting_stock.fitness)
    best_fitness = cutting_stock.fitness(best_solution)

    return best_solution, best_fitness, generations

if __name__ == "__main__":
    best_solution, best_fitness, generations = genetic_algorithm(10, 2, 0.7, 10, local_search=True, activity_merging=True)

    print("Generations:", generations)
    print("Best solution:", best_solution)
    print("Best fitness:", best_fitness)
    print("Valid solution:", cutting_stock.is_valid(best_solution))

    for _ in range(100):
        solution = cutting_stock.generate_random_feasible_solution()

        original_cost = cutting_stock.fitness(solution)
        original_activities = len(solution)

        solution = cost_aware_local_search(solution)
        solution = merge_activities(solution)

        improved_cost = cutting_stock.fitness(solution)
        improved_activities = len(solution)

        assert cutting_stock.is_valid(solution)
        assert improved_cost <= original_cost
        assert improved_activities <= original_activities

        print("Cost:", original_cost, "->", improved_cost)
        print("Activities:", original_activities, "->", improved_activities)