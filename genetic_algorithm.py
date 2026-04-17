import math
import random
import os

class GeneticAlgorithm:
    def __init__(self, config):
        self.population_size = config["population_size"]
        self.interval = config["interval"]
        self.coeficients = config["coeficients"]
        self.precision = config["precision"]
        self.probability_crossover = config["probability_crossover"]
        self.probability_mutation = config["probability_mutation"]
        self.steps = config["steps"]

        self.max_history = []
        self.mean_history = []

        a, b = self.interval

        self.l = math.ceil(math.log2(( b - a) * (10**self.precision)))
        self.d = (b - a) / 2**self.l

        self.population = self.generate_population()


    def generate_population(self):
        """
        creeaza populatia intiiala de cromozomi sub forma de siruri binare,
        in mod aleator
        """
        initial_population = []

        for _ in range(self.population_size):
            chromosome = "".join(random.choices(['0', '1'], k = self.l))
            initial_population.append(chromosome)

        return initial_population
    

    def decode(self, cromozome):
        """
        transforma un sir binar in index intreg. il decodifica intr un x real, aferent 
        intervalului dat
        """
        index = int(cromozome, 2)

        return self.interval[0] + index * self.d
    

    def fitness(self, x):
        """
        fitness ul unui cromozom din populatie pentru un anumit numar real x decodificat
        """
        a, b, c = self.coeficients
        
        return a*x**2 + b*x + c
    

    def max_fitness(self):
        """
        performanta celui mai bun cromozom
        """
        return max(self.population_fitness)
    

    def mean_fitness(self):
        """
        valoarea medie a fitness ului intregii populatii curente
        """
        return sum(self.population_fitness) / self.population_size
    

    # calculam fitness ul pe populatie, sumele cumulative, probabilitatile
    def evaluate_population(self):
        """
        constuiesre probabilitatile de selectie si probabilitatile cumulate (intervalul pentru selectie)
        """
        self.num_values = [self.decode(x) for x in self.population]
        self.population_fitness = [ self.fitness(self.num_values[i]) for i in range(self.population_size)]

        # fitness ul total 
        self.F = sum (self.population_fitness)
        self.probabilities = [ (self.population_fitness[i] / self.F) for i in range(self.population_size)]
        
        # intervalele probabiltatilor de selectie 
        self.cumulative_sums = [0] * (self.population_size + 1)
        for i in range(self.population_size):
            self.cumulative_sums[i+1] = self.cumulative_sums[i] + self.probabilities[i]

        self.cumulative_sums[-1] = 1.0


    
    def selection(self, u):
        """
        aici are loc selectia cromozomului in lista de probabilitati cumulate
        pe baza unei cautari binare ( caut cel mami mic maxim  fata de u )
        """
        left, right = 0, len(self.cumulative_sums) - 1

        while left <= right :
            mid = (left + right) // 2

            if self.cumulative_sums[mid] <= u:
                left = mid +1 
            else :
                right = mid -1 

        return right
    

    def get_elite(self):
        """
        identifica individul cu cel mai bun fitness -> elitist
        """
        best_fitness = max(self.population_fitness)
        elite_index = self.population_fitness.index(best_fitness)
        return self.population[elite_index]
    

    def perform_selection(self, first_step, fout):
        """
        cream generatie P'(t) intermediara alegand primii n-i cromozomi prin metoda ruletei
        """
        new_population = []

        for _ in range(self.population_size - 1):
            u = random.random()
            index = self.selection(u)

            if first_step :
                print(f"u = {u} selectam cromozomul {index+1}", file= fout)
            new_population.append(self.population[index])
            
        return new_population
    

    def crossover_2(self, parent1, parent2):
        """
        incrucisarea cu un signur punct de taietura intre 2 cromozomi
        """
        point = random.randint(0, self.l - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2, point


    def crossover_3(self, parent1, parent2, parent3):
        """
        incrucisarea cu un singur punct de taietura intre 3 cromozomi ( circular )
        """
        point = random.randint(0, self.l - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent3[point:]
        child3 = parent3[:point] + parent1[point:]

        return child1, child2, child3, point


    def perform_crossover(self, first_step, fout):
        """
        etapa de incrucisare a populatiei : grupeaza participantii pentru a i recombina
        se protejeaza cromozomul elitist, de pe pozitia population_size - 1
        """
        crossover_participants = []
        for i in range(self.population_size):

            # ultimul meu cromozom e cel elitist si vreau sa il pastrez 
            # deci ii voi genera o probabilitate mai mare decat pc
            if self.population_size - 1 == i:
                u = random.uniform(self.probability_crossover, 1.0)

            else :
                u = random.random()

            if u < self.probability_crossover:
                if first_step:
                    print(f"{i+1}: {self.population[i]} u = {u} < {self.probability_crossover} participa", file = fout)
                crossover_participants.append(i)
            else :
                if first_step:
                    print(f"{i+1}: {self.population[i]} u = {u}", file = fout)

        if first_step:
            print("\n", file = fout)

        number_participants = len(crossover_participants)
        if number_participants >= 2:
            limit = number_participants if number_participants % 2 == 0 else number_participants - 3

            for i in range(0, limit, 2):
                index1 = crossover_participants[i]
                index2 = crossover_participants[i+1]

                parent1, parent2 = self.population[index1], self.population[index2]
                child1, child2, point = self.crossover_2(parent1, parent2)

                if first_step:
                    print(f"Recombinare dintre cromozomul {index1+1} cu cromozomul {index2+1}:", file= fout)
                    print(f"{parent1} {parent2} punct {point}", file= fout )
                    print(f"Rezultat {child1} {child2}", file= fout)

                self.population[index1], self.population[index2] = child1, child2
                
            if number_participants % 2 == 1 and number_participants >= 3:
                index1 = crossover_participants[-3]
                index2 = crossover_participants[-2]
                index3 = crossover_participants[-1]

                parent1, parent2, parent3 = self.population[index1], self.population[index2], self.population[index3]

                child1, child2, child3, point = self.crossover_3(parent1, parent2, parent3)

                if first_step:
                    print(f"Recombinare dintre cromozomii {index1+1}, {index2+1}, {index3+1}:", file= fout)
                    print(f"{parent1} {parent2} {parent3} punct {point}", file= fout )
                    print(f"Rezultat {child1} {child2} {child3}", file= fout)

                self.population[index1], self.population[index2], self.population[index3] = child1, child2, child3

        if first_step:
            print("\nDupa recombinare: ", file=fout)
            self.print_population(fout)


    def perform_mutation(self, first_step, fout):
        """
        parcurgm cromozomii si, pe baza probabilitatiii, inversam o anumita gena
        se protejeaza cromozomul elitist de pe pozitia population_size - 1
        """

        if first_step:
            print(f"\nProbabiliatte de mutatie pentru fiecare gena {self.probability_mutation}", file= fout)

        mutated_chromosomes = []

        for i in range(self.population_size):
            if i == self.population_size - 1:
                continue

            chromosome = self.population[i]
            genes = list(chromosome)
            mutated = False

            for j in range(self.l):
                u = random.random()

                if u < self.probability_mutation:
                    mutated = True
                    if genes[j] == '0':
                        genes[j] = '1'
                    else :
                        genes[j] = '0'

            if mutated:
                self.population[i] = "".join(genes)
                mutated_chromosomes.append(i+1)
        
        if first_step:
            print("\nAu fost modiifcati cromozomii:", file = fout)
            for i in mutated_chromosomes:
                print(i, file = fout)
            
            print("\nDupa mutatie:", file = fout)
            self.print_population(fout)

    
    def print_population(self, fout):
        """
        detaliile despre populatie
        """

        for i in range(self.population_size):
            x = self.decode(self.population[i])
            f = self.fitness(x)
            print(f"{i+1}: {self.population[i]} x = {x} f = {f}", file = fout)

        
    def print_initial_state(self, fout):
        """
        scrie in fisier detaliile de la inceput
        """

        print("\nPopulatia intitiala", file = fout)
        self.print_population(fout)

        print("\nProbabilitati selectie", file = fout)
        for i in range(self.population_size):
            print(f"cromozom {i+1} probabilitate {self.probabilities[i]}", file = fout)

        print("\nIntervale probabilitati selectie", file = fout)
        for i in range(self.population_size+1):
            print(self.cumulative_sums[i], end = " ", file = fout)
        

    def evolve(self, first_step, fout):
        """
        aici are loc simularea uni singure generatii
        selectam elita curenta, selectam prin ruleta noua populatie, incrucisare si mutatie
        """
        
        elite_chromosome = self.get_elite()

        self.population = self.perform_selection(first_step, fout)
        self.population.append(elite_chromosome)

        if first_step:
            print("\nDupa selectie", file = fout)
            self.print_population(fout)
            print(f"\nProbabilitatea de incrucisare {self.probability_crossover}", file = fout)

        self.perform_crossover(first_step, fout)
        self.perform_mutation(first_step, fout)


    def run(self, index):
        """
        parcurgem prin fiecare etapa de evolutie si returnam media si maximul fitness ulei
        pentru plotarea graficelor
        """

        output_folder = "evolutii"
        os.makedirs(output_folder, exist_ok = True)

        file_path = os.path.join(output_folder, f"Evolutie_{index+1}.txt")
        
        with open(file_path, "w") as fout:

            for step in range(self.steps):
                self.evaluate_population()

                self.max_history.append(self.max_fitness())
                self.mean_history.append(self.mean_fitness())

                first_step = ( step == 0)
                if first_step:
                    self.print_initial_state(fout)

                self.evolve(first_step, fout)

            print("\nEvolutia maximului", file = fout)
            for maxim in self.max_history:
                print(maxim, file = fout)
                
            print("\nEvolutia mediei", file = fout)
            for mean in self.mean_history:
                print(mean, file = fout)

        return self.mean_history, self.max_history



     