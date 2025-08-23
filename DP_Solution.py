import time
import statistics
import matplotlib.pyplot as plt
from typing import List, Tuple

def solve_dp(products: List[Tuple[str, str, int, int]], capacity_W: int) -> Tuple[int, List[str]]:
    n = len(products)
    # dp[i][w] = mejor valor usando los primeros i productos con capacidad w
    dp = [[0] * (capacity_W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        pid, name, weight, value = products[i-1]
        for w in range(capacity_W + 1):
            dp[i][w] = dp[i-1][w]  # caso sin usar producto i
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weight] + value)

    best_value = dp[n][capacity_W]

    # reconstrucción de ítems elegidos
    chosen_ids = []
    w = capacity_W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:  # significa que el item i-1 fue usado
            pid, _, weight, value = products[i-1]
            chosen_ids.append(pid)
            w -= weight

    chosen_ids.reverse()
    return best_value, chosen_ids


# Catálogos
C1 = [
    ("P01","Chips Box",1,6),("P02","Soda Crate",2,11),("P03","Candy Bulk",3,16),
    ("P04","Water Pack",4,21),("P05","Fruit Crate",5,26),("P06","Ice Cream Bin",6,31),
    ("P07","BBQ Sauce Case",7,36),("P08","Snack Variety",8,40),
    ("P09","Cleaning Supplies",9,45),("P10","First-Aid Kits",10,50)
]

C2 = [
    ("Q10","Assorted Gadgets",10,60),("Q20","Party Drinks Pallet",20,100),
    ("Q30","Outdoor Grill",30,120),("Q35","Mini Freezer",35,130),
    ("Q40","Tool Chest",40,135),("Q45","Camp Bundle",45,140),
    ("Q50","Generator",50,150)
]

# --- Benchmarking test con IA ---

def benchmark_dp(catalog, capacities, repetitions = 5):
    results = []
    for cap in capacities:
        times = []
        best_value, chosen_ids = None, None
        for _ in range(repetitions):
            start = time.perf_counter()
            best_value, chosen_ids = solve_dp(catalog, cap)
            end = time.perf_counter()
            times.append((end - start) * 1000)  # ms

        median_time = statistics.median(times)

        # Validación
        total_weight = sum(item[2] for item in catalog if item[0] in chosen_ids)
        total_value = sum(item[3] for item in catalog if item[0] in chosen_ids)
        assert total_weight <= cap, "Capacidad excedida"
        assert best_value == total_value, "Valor inconsistente"

        results.append((cap, median_time, best_value, chosen_ids))
    return results


# --- Ejecutar pruebas ---
capacities = [20, 35, 50, 65, 80, 95, 110, 140]

results_C1 = benchmark_dp(C1, capacities)
results_C2 = benchmark_dp(C2, capacities)

print("Resultados C1:", results_C1)
print("Resultados C2:", results_C2)

# --- Graficar ---
def plot_runtime(results, catalog_name):
    x = [cap for cap, _, _, _ in results]
    y = [time for _, time, _, _ in results]
    plt.figure()
    plt.plot(x, y, marker="o")
    plt.xlabel("Capacidad")
    plt.ylabel("Tiempo (ms)")
    plt.title(f"Runtime vs Capacidad - {catalog_name}")
    plt.yscale("log")  # opcional, si quieres escala log
    plt.grid(True)
    plt.show()

plot_runtime(results_C1, "C1")
plot_runtime(results_C2, "C2")
