from typing import List, Tuple
import matplotlib.pyplot as plt
import statistics, time

def _fractional_upper_bound(sorted_items, idx, remW):
    if remW <= 0: return 0.0
    total = 0.0
    for j in range(idx, len(sorted_items)):
        pid, name, w, v, dens = sorted_items[j]
        if w <= remW: remW -= w; total += v
        else: total += dens * remW; break
    return total

def solve_bnb(products: List[Tuple[str,str,int,int]], capacity_W: int):
    if capacity_W <= 0: return 0, []
    items = [(pid, name, w, v, v/w) for pid, name, w, v in products if w > 0]
    items.sort(key=lambda x: (-x[4], x[2], x[0]))
    best_value, best_sel, n = 0, [], len(items)
    stack = [(0, 0, 0, [])]
    while stack:
        idx, curW, curV, chosen = stack.pop()
        if curV > best_value: best_value, best_sel = curV, chosen
        if idx >= n: continue
        remW = capacity_W - curW
        if remW <= 0: continue
        bound = curV + _fractional_upper_bound(items, idx, remW)
        if bound <= best_value + 1e-12: continue
        pid, name, w, v, dens = items[idx]
        if curW + w <= capacity_W:
            stack.append((idx+1, curW, curV, chosen))
            stack.append((idx+1, curW + w, curV + v, chosen + [pid]))
        else:
            stack.append((idx+1, curW, curV, chosen))
    return best_value, best_sel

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
CAPS = [0,5,10,15,20,25,30,35,40,45,50]


def benchmark_dp(catalog, capacities, repetitions = 5):
    results = []
    for cap in capacities:
        times = []
        best_value, chosen_ids = None, None
        for _ in range(repetitions):
            start = time.perf_counter()
            best_value, chosen_ids = solve_bnb(catalog, cap)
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