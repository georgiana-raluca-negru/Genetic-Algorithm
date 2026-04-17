# Genetic Algorithm for Function Maximization

##  Project Description
This project implements a genetic algorithm developed from scratch, designed to find the maximum of a positive function over a given domain. The  function (fitness) being evaluated is a 2nd-degree polynomial, with coefficients defined by the user.

The program simulates the process of natural evolution of a population, passing successively through the stages of **selection**, **crossover**, and **mutation**. 

##  Technical Specifications & Features
* **Encoding:** Bit representation of chromosomes based on the required precision.
* **Selection:** The algorithm uses the roulette wheel selection method (fitness-proportionate selection). The search for the interval corresponding to each chromosome is efficiently handled using the **binary search** algorithm.
* **Elitist Strategy:** The best individual in the population (the one with the highest fitness) is protected and automatically passes, unaltered, into the next generation.
* **Crossover:** A single-point crossover method was implemented.
* **Graphical Representation:** The project includes a suggestive graphical interface (plot) that visually displays the algorithm's performance evolution across generations.

##  Input Data
The algorithm is fully configurable and receives the following parameters:
* Population size (total number of chromosomes)
* Domain of definition for the function (endpoints of a closed interval)
* Parameters for the function to be maximized (coefficients of the 2nd-degree polynomial)
* Working precision (used for discretizing the interval)
* Recombination (crossover) probability
* Mutation probability
* Number of algorithm steps (generations)

##  Output Data 
Upon execution, the program generates a detailed text file (e.g., `Evolution.txt`) that transparently documents the mathematical calculations and the algorithm's decisions. 

### Detailed Structure for Stage 1:
* **Initial Population:** The bit representation ($B_i$), the corresponding decoded value ($X_i$), and the fitness function value ($f(X_i)$) for each individual.
* **Selection Probabilities:** The calculation of the individual probability ($p_i = \frac{f(X_i)}{\sum_j f(X_j)}$) and the cumulative probabilities ($q_i$) for the roulette wheel.
* **Selection Process:** Displaying the random number $u$ generated uniformly over the [0, 1) interval and highlighting the selected chromosome.
* **Crossover:** Highlighting the participating chromosomes, the formed pairs, the crossover point, and the resulting generation.
* **Mutation:** The resulting population after applying random bit mutations.

### Structure for Stages 2 - N:
To keep the log readable, the remaining stages report only a summary of the performance evolution:
* The maximum fitness value within the population ($Max Fitness = \max_i f(X_i)$).
* The mean fitness value of the population ($Mean Fitness = \frac{1}{n} \sum_i f(X_i)$).