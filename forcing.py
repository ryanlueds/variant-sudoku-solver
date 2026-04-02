from z3 import *
import time

def solve():
    s = Solver()

    cells = [[Int(f"v_{r}_{c}") for c in range(9)] for r in range(9)]
    for r in range(9):
        for c in range(9):
            s.add(cells[r][c] >= 1, cells[r][c] <= 9)

    for r in range(9):
        s.add(Distinct(cells[r]))
    for c in range(9):
        s.add(Distinct([cells[r][c] for r in range(9)]))

    # region ids
    reg = [[Int(f"reg_{r}_{c}") for c in range(9)] for r in range(9)]
    for r in range(9):
        for c in range(9):
            s.add(reg[r][c] >= 0, reg[r][c] <= 8)

    for k in range(9):
        s.add(Sum([If(reg[r][c] == k, 1, 0) for r in range(9) for c in range(9)]) == 9)

    for k in range(9):
        for d in range(1, 10):
            s.add(Sum([If(And(reg[r][c] == k, cells[r][c] == d), 1, 0) for r in range(9) for c in range(9)]) == 1)

    is_circ = [[Bool(f"circ_{r}_{c}") for c in range(9)] for r in range(9)]
    
    for k in range(9):
        s.add(Sum([If(And(reg[r][c] == k, is_circ[r][c]), 1, 0) for r in range(9) for c in range(9)]) == 1)

    # circle is leftmost cell of topmost row of the region (reading order)
    for r in range(9):
        for c in range(9):
            for r_p in range(9):
                for c_p in range(9):
                    if r_p < r or (r_p == r and c_p < c):
                        # If (r, c) is the circle, no cell before it can be in the same region
                        s.add(Implies(is_circ[r][c], reg[r_p][c_p] != reg[r][c]))

    for r in range(9):
        for c in range(9):
            for v in range(1, 10):
                if r + v > 9:
                    s.add(Not(And(is_circ[r][c], cells[r][c] == v)))
                else:
                    same_region = And([reg[r+i][c] == reg[r][c] for i in range(v)])
                    if r + v < 9:
                        different_region = (reg[r+v][c] != reg[r][c])
                    else:
                        different_region = True
                    s.add(Implies(And(is_circ[r][c], cells[r][c] == v), 
                                  And(same_region, different_region)))

    for d in range(1, 10):
        s.add(Sum([If(And(is_circ[r][c], cells[r][c] == d), 1, 0) for r in range(9) for c in range(9)]) == 1)

    # each region is orthogonally connected
    reg_dist = [[Int(f"rdist_{r}_{c}") for c in range(9)] for r in range(9)]
    for r in range(9):
        for c in range(9):
            s.add(reg_dist[r][c] >= 0, reg_dist[r][c] <= 8)
            s.add(Implies(is_circ[r][c], reg_dist[r][c] == 0))
            
            neighbors = []
            if r > 0: neighbors.append((r-1, c))
            if r < 8: neighbors.append((r+1, c))
            if c > 0: neighbors.append((r, c-1))
            if c < 8: neighbors.append((r, c+1))
            
            # non-circle cells must have a neighbor in the same region with a smaller distance
            s.add(Implies(Not(is_circ[r][c]),
                          Or([And(reg[nr][nc] == reg[r][c], reg_dist[nr][nc] < reg_dist[r][c]) 
                              for nr, nc in neighbors])))

    # circles must be orthogonally connected
    extra_dist = [[Int(f"edist_{r}_{c}") for c in range(9)] for r in range(9)]
    for r in range(9):
        for c in range(9):
            s.add(extra_dist[r][c] >= 0, extra_dist[r][c] <= 8)
            # '1' -> arbitrary value, but does need to be 1-9
            s.add(Implies(And(is_circ[r][c], cells[r][c] == 1), extra_dist[r][c] == 0))
            
            neighbors = []
            if r > 0: neighbors.append((r-1, c))
            if r < 8: neighbors.append((r+1, c))
            if c > 0: neighbors.append((r, c-1))
            if c < 8: neighbors.append((r, c+1))
            
            s.add(Implies(And(is_circ[r][c], cells[r][c] != 1),
                          Or([And(is_circ[nr][nc], extra_dist[nr][nc] < extra_dist[r][c]) 
                              for nr, nc in neighbors])))

    print("Solving...")
    start_time = time.time()
    if s.check() == sat:
        print(f"Solved in {time.time() - start_time:.2f}s\n")
        m = s.model()
        for r in range(9):
            row = ""
            for c in range(9):
                val = m[cells[r][c]]
                if is_true(m[is_circ[r][c]]):
                    row += f"({val})"
                else:
                    row += f" {val} "
            print(row)
        
        print("\nRegions (0-8):")
        for r in range(9):
            print(" ".join(f"{m[reg[r][c]]}" for c in range(9)))
    else:
        print("No solution found (unsat)")

if __name__ == "__main__":
    solve()
