from typing import List, Tuple

def solve_method(products: List[Tuple[str, str, int, int]], capacity_W: int) -> Tuple[int, List[str]]:
    n = len(products)
    dp = [0] * (capacity_W + 1)
    parent = [None] * (capacity_W + 1)

    for i, (pid, name, weight, value) in enumerate(products):
        for w in range(capacity_W, weight - 1, -1):
            if dp[w - weight] + value > dp[w]:
                dp[w] = dp[w - weight] + value
                parent[w] = (i, w - weight) 

    best_value = dp[capacity_W]
    
    chosen_ids = []
    w = capacity_W
    while w > 0 and parent[w] is not None:
        i, prev_w = parent[w]
        pid, _, weight, value = products[i]
        chosen_ids.append(pid)
        w = prev_w

    chosen_ids.reverse()
    return best_value, chosen_ids

    
#datos de prueba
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

print(solve_method(C1, 10))   
print(solve_method(C2, 50))   
print(solve_method(C1, 0))    # edge case: capacidad 0
print(solve_method(C2, 5))    # edge case: todo demasiado pesado
