import json
import os
import matplotlib.pyplot as plt
from genetic_algorithm import GeneticAlgorithm

def plot_evolution(mean_history, max_history, i):
    plt.figure(figsize=(10,6))
    plt.plot(max_history, label = "Fitness maxim", color = "red", linewidth = 2)
    plt.plot(mean_history, label = "Fitness mediu", color = "blue", linestyle = "--")

    plt.title("Evoluatia performaneti Algoritmului Genetic")
    plt.xlabel("Generatia")
    plt.ylabel("Valoarea de fitness")

    plt.legend()
    plt.grid(True, linestyle = ':', alpha = 0.7)

    os.makedirs("graphs", exist_ok = True)

    file_name = f"Example_{i+1}.png"
    file_path = os.path.join("graphs", file_name)
    plt.savefig(file_path, dpi = 300, bbox_inches = 'tight')

    plt.close()


if __name__ == "__main__":
    try:
        with open('config.json', 'r') as file:
            data = json.load(file)

        for i in range(len(data)):
            example = data[i]
            ga = GeneticAlgorithm(example)
            mean_history, max_history = ga.run(i)
            plot_evolution(mean_history, max_history, i)

    except FileNotFoundError:
        print("Eroare: Nu s a gasit fisierul config.json")
    except Exception as e:
        print(f"A aparut o eroare neasteptata: {e}")




