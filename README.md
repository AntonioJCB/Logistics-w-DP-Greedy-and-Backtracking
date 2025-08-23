# Logistics-w-DP-Greedy-and-Backtracking

This project demonstrates and benchmarks different algorithms for solving the **Knapsack Problem** in logistics scenarios. It includes implementations using **Dynamic Programming (DP)** and **Branch and Bound (Backtracking)**, and visualizes their performance.

## Problem Statement

Given a set of products, each with a weight and value, and a maximum capacity, select a subset of products to maximize the total value without exceeding the capacity.

## Algorithms Implemented

### 1. Dynamic Programming (DP)

- File: `DP_Solution.py`
- Solves the 0/1 Knapsack Problem efficiently using a DP table.
- Recovers the chosen items for the optimal solution.

### 2. Branch and Bound (Backtracking)

- File: `Backtracking_Solution.py`
- Uses a stack-based approach with upper bounds (fractional knapsack) to prune the search space.
- Finds the optimal solution and chosen items.

## Catalogs

Two product catalogs are provided for benchmarking:

- **C1**: 10 small items (e.g., Chips Box, Soda Crate, etc.)
- **C2**: 7 larger items (e.g., Assorted Gadgets, Generator, etc.)

## Benchmarking & Visualization

- Both scripts benchmark their respective algorithms over a range of capacities.
- Median runtime (ms) is measured for each capacity.
- Results are validated for correctness.
- Runtimes are plotted using Matplotlib (log scale for clarity).

## How to Run

1. **Install Python 3** and required packages:
   ```powershell
   pip install matplotlib
   ```
2. **Run the scripts:**
   ```powershell
   python DP_Solution.py
   python Backtracking_Solution.py
   ```
3. **View Results:**
   - Console output shows results for each catalog and capacity.
   - Runtime plots will appear for each algorithm and catalog.

Plots show runtime vs. capacity for each catalog and algorithm.

## File Structure

- `DP_Solution.py` — Dynamic Programming solution and benchmarking
- `Backtracking_Solution.py` — Branch and Bound solution and benchmarking
- `README.md` — Project documentation

## Notes

- Both algorithms guarantee optimal solutions for the 0/1 Knapsack Problem.
- The backtracking approach uses upper bounds for efficient pruning.
- The DP approach is generally faster for small/medium instances.

## Authors

- Fernando Camou Bejarano A01255376
- Antonio Jesus Calderon Burgos A01255264
- Luis Carlos Mares Rivera A01255399
- Marco Antonio Ibarra Yedra A01253370
