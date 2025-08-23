from typing import List, Tuple
import time
import matplotlib.pyplot as plt
import statistics

# -----------------------------
# Método greedy (valor por kg)
# -----------------------------
def solve_method(products: List[Tuple[str, str, int, int]],
                 capacity_W: int) -> (int, List[str]):
    # Ordenar por valor/weight (descendente), luego por peso ascendente, luego por id ascendente
    value_per_kilogram = sorted(
        products,
        key=lambda x: (-x[3]/x[2], x[2], x[0])
    )

    best_value = 0
    chosen_ids = []
    remaining_capacity = capacity_W

    for pid, name, weight, value in value_per_kilogram:
        if weight <= remaining_capacity:
            chosen_ids.append(pid)
            best_value += value
            remaining_capacity -= weight

    return best_value, chosen_ids

# -----------------------------
# Método exacto (0-1 Knapsack)
# -----------------------------
def exact_method(products: List[Tuple[str, str, int, int]], capacity_W: int) -> (int, List[str]):
    n = len(products)
    dp = [[0]*(capacity_W+1) for _ in range(n+1)]
    
    for i in range(1, n+1):
        pid, name, weight, value = products[i-1]
        for w in range(capacity_W+1):
            if weight <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-weight] + value)
            else:
                dp[i][w] = dp[i-1][w]
    
    # Reconstruir productos elegidos
    chosen_ids = []
    w = capacity_W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            pid, name, weight, value = products[i-1]
            chosen_ids.append(pid)
            w -= weight

    chosen_ids.reverse()
    best_value = dp[n][capacity_W]
    return best_value, chosen_ids

# -----------------------------
# Catálogos y capacidades
# -----------------------------
c1 = [("P01","Chips Box",1,6),("P02","Soda Crate",2,11),("P03","Candy Bulk",3,16),
      ("P04","Water Pack",4,21),("P05","Fruit Crate",5,26),("P06","Ice Cream Bin",6,31),
      ("P07","BBQ Sauce Case",7,36),("P08","Snack Variety",8,40),
      ("P09","Cleaning Supplies",9,45),("P10","First-Aid Kits",10,50)]

c2 = [("Q10","Assorted Gadgets",10,60),("Q20","Party Drinks Pallet",20,100),
      ("Q30","Outdoor Grill",30,120),("Q35","Mini Freezer",35,130),
      ("Q40","Tool Chest",40,135),("Q45","Camp Bundle",45,140),
      ("Q50","Generator",50,150)]

capacity = [0,20,35,50,65,80,95,110,140]

# -----------------------------
# Función para benchmark
# -----------------------------
def benchmark_method(method, catalog, capacity, repetitions=5):
    runtimes = []
    results = []

    for _ in range(repetitions):
        start = time.time()
        value, ids = method(catalog, capacity)
        end = time.time()
        runtimes.append((end - start) * 1000)  # ms
        results.append((value, ids))
    
    median_runtime = statistics.median(runtimes)
    median_value, median_ids = results[0]
    return median_runtime, median_value, median_ids

# -----------------------------
# Ejecutar benchmark para cada catalogo y capacidad
# -----------------------------
medians_c1 = []
values_c1 = []
medians_c2 = []
values_c2 = []

for cap in capacity:
    runtime, value, ids = benchmark_method(solve_method, c1, cap)
    medians_c1.append(runtime)
    values_c1.append(value)

for cap in capacity:
    runtime, value, ids = benchmark_method(solve_method, c2, cap)
    medians_c2.append(runtime)
    values_c2.append(value)

# -----------------------------
# Graficar Runtime vs Capacity
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(capacity, medians_c1, marker='o')
plt.xlabel("Capacity (kg)")
plt.ylabel("Median Runtime (ms)")
plt.title("C1: Runtime vs Capacity")
plt.yscale('log')
plt.show()

plt.figure(figsize=(8,5))
plt.plot(capacity, medians_c2, marker='o')
plt.xlabel("Capacity (kg)")
plt.ylabel("Median Runtime (ms)")
plt.title("C2: Runtime vs Capacity")
plt.yscale('log')
plt.show()

# -----------------------------
# Calcular y graficar Greedy Value Gap vs Capacity
# -----------------------------
greedy_gaps_c1 = [exact_method(c1, cap)[0] - val for cap, val in zip(capacity, values_c1)]
greedy_gaps_c2 = [exact_method(c2, cap)[0] - val for cap, val in zip(capacity, values_c2)]

plt.figure(figsize=(8,5))
plt.plot(capacity, greedy_gaps_c1, marker='o')
plt.xlabel("Capacity (kg)")
plt.ylabel("Greedy Value Gap")
plt.title("C1: Greedy Value Gap vs Capacity")
plt.show()

plt.figure(figsize=(8,5))
plt.plot(capacity, greedy_gaps_c2, marker='o')
plt.xlabel("Capacity (kg)")
plt.ylabel("Greedy Value Gap")
plt.title("C2: Greedy Value Gap vs Capacity")
plt.show()
