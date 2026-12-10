from CuttingStock import CuttingStock
from GeneticAlgorithm import genetic_algorithm
from statistics import mean
import csv
import winsound

# Problem 1
stock1 = {10: 100, 13: 130, 15: 150}

demand1 = {3: 5, 4: 2, 5: 1, 6: 2,
          7: 4, 8: 2, 9: 1, 10: 3}

# Problem 2
stock2 = {
    4300: 86, 4250: 85, 4150: 83, 3950: 79,
    3800: 68, 3700: 66, 3550: 64, 3500: 63
}

demand2 = {
    2350: 2, 2250: 4, 2200: 4, 2100: 15,
    2050: 6, 2000: 11, 1950: 6, 1900: 15,
    1850: 13, 1700: 5, 1650: 2, 1350: 9,
    1300: 3, 1250: 6, 1200: 10, 1150: 4,
    1100: 8, 1050: 3
}

cutting_stock1 = CuttingStock(stock1, demand1)
cutting_stock2 = CuttingStock(stock2, demand2)


with open("BaselineIndividualResults.csv", "w", newline="") as IndividualResults:
    with open("BaselineMeanResults.csv", "w", newline="") as MeanResults:
        individual_writer = csv.writer(IndividualResults)
        mean_writer = csv.writer(MeanResults)
        individual_writer.writerow(["Problem", "Algorithm", "Population Size", "Tournament Size", "Mutation Probability", "Time Limit", "Run", "Fitness", "Generations", "Validity"])
        mean_writer.writerow(["Problem", "Algorithm", "Population Size", "Tournament Size", "Mutation Probability", "Time Limit", "Mean Fitness", "Mean Generations"])

        time_limit=5
        for cutting_stock in [cutting_stock1, cutting_stock2]:
            problem_number = 1 if cutting_stock == cutting_stock1 else 2
            print(f"Problem {problem_number} Results:")
            for population_size_setting in [10, 30, 50]:
                for tournament_size_setting in [2, 3, 5]:
                    for mutation_probability_setting in [0.1, 0.3, 0.5, 0.7, 1.0]:
                        best_fitnesses = []
                        best_generations = []

                        print("Baseline Genetic Algorithm Results:")
                        print(f"Population Size: {population_size_setting}")
                        print(f"Tournament Size: {tournament_size_setting}")
                        print(f"Mutation Probability: {mutation_probability_setting}")
                        print(f"Time Limit: {time_limit} second(s)")

                        for run in range(10):
                            best_solution, best_fitness, generations = genetic_algorithm(cutting_stock, population_size_setting, tournament_size=tournament_size_setting, mutation_probability=mutation_probability_setting, time_limit=time_limit, stock_replacement=False, activity_merging=False)
                            best_fitnesses.append(best_fitness)
                            best_generations.append(generations)
                            print(f"Run {run + 1}: Best Fitness = {best_fitness}, Generations = {generations}, Validity = {cutting_stock.is_valid(best_solution)}")
                            individual_writer.writerow([problem_number, "Baseline GA", population_size_setting, tournament_size_setting, mutation_probability_setting, time_limit, run + 1, best_fitness, generations, cutting_stock.is_valid(best_solution)])
                            IndividualResults.flush()
                        print("Mean Fitness:", mean(best_fitnesses))
                        print("Mean Generations:", mean(best_generations))
                        mean_writer.writerow([problem_number, "Baseline GA", population_size_setting, tournament_size_setting, mutation_probability_setting, time_limit, mean(best_fitnesses), mean(best_generations)])
                        MeanResults.flush()
                    winsound.Beep(1000, 500)
                winsound.Beep(1000, 500)
            winsound.Beep(1000, 500)
winsound.Beep(1000, 500)

with open("NovelIndividualResults.csv", "w", newline="") as IndividualResults:
    with open("NovelMeanResults.csv", "w", newline="") as MeanResults:
        individual_writer = csv.writer(IndividualResults)
        mean_writer = csv.writer(MeanResults)
        individual_writer.writerow(["Problem", "Algorithm", "Population Size", "Tournament Size", "Mutation Probability", "Time Limit", "Run", "Fitness", "Generations", "Validity"])
        mean_writer.writerow(["Problem", "Algorithm", "Population Size", "Tournament Size", "Mutation Probability", "Time Limit", "Mean Fitness", "Mean Generations"])

        time_limit=5
        for cutting_stock in [cutting_stock1, cutting_stock2]:
            problem_number = 1 if cutting_stock == cutting_stock1 else 2
            print(f"Problem {problem_number} Results:")
            for population_size_setting in [10, 30, 50]:
                for tournament_size_setting in [2, 3, 5]:
                    for mutation_probability_setting in [0.1, 0.3, 0.5, 0.7, 1.0]:
                        best_fitnesses = []
                        best_generations = []

                        print("Novel Genetic Algorithm Results:")
                        print(f"Population Size: {population_size_setting}")
                        print(f"Tournament Size: {tournament_size_setting}")
                        print(f"Mutation Probability: {mutation_probability_setting}")
                        print(f"Time Limit: {time_limit} second(s)")

                        for run in range(10):
                            best_solution, best_fitness, generations = genetic_algorithm(cutting_stock, population_size_setting, tournament_size=tournament_size_setting, mutation_probability=mutation_probability_setting, time_limit=time_limit, stock_replacement=True, activity_merging=True)
                            best_fitnesses.append(best_fitness)
                            best_generations.append(generations)
                            print(f"Run {run + 1}: Best Fitness = {best_fitness}, Generations = {generations}, Validity = {cutting_stock.is_valid(best_solution)}")
                            individual_writer.writerow([problem_number, "Novel GA", population_size_setting, tournament_size_setting, mutation_probability_setting, time_limit, run + 1, best_fitness, generations, cutting_stock.is_valid(best_solution)])
                            IndividualResults.flush()
                        print("Mean Fitness:", mean(best_fitnesses))
                        print("Mean Generations:", mean(best_generations))
                        mean_writer.writerow([problem_number, "Novel GA", population_size_setting, tournament_size_setting, mutation_probability_setting, time_limit, mean(best_fitnesses), mean(best_generations)])
                        MeanResults.flush()
                    winsound.Beep(1000, 500)
                winsound.Beep(1000, 500)
            winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)