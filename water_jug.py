from math import gcd

def if_possible(j1, j2, target):
    if target == 0:
        return True
    if target > max(j1, j2):
        return False
    return target % gcd(j1, j2) == 0

def w_jug(j1_cap, j2_cap, state, target, visited=None, path=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []

    j1, j2 = state 
    visited.add(state)
    path.append(state)

    # Goal check
    if j1 == target or j2 == target:
        print("\nPath found:")
        for index, step in enumerate(path):
            print(f"{index}: {step}")
        return True

    # Generate 6 possible moves
    next_states = [
        (j1, j2_cap),                                             # Fill Jug 2
        (j1_cap, j2),                                             # Fill Jug 1
        (j1, 0),                                                  # Empty Jug 2
        (0, j2),                                                  # Empty Jug 1
        (j1 - min(j1, j2_cap - j2), j2 + min(j1, j2_cap - j2)),   # Pour Jug 1 -> Jug 2
        (j1 + min(j2, j1_cap - j1), j2 - min(j2, j1_cap - j1)),   # Pour Jug 2 -> Jug 1
    ]

    for n in next_states:
        # Ensure states remain within valid capacities
        if 0 <= n[0] <= j1_cap and 0 <= n[1] <= j2_cap:
            if n not in visited:
                # Pass a COPY of visited so backtracked branches don't block other paths
                if w_jug(j1_cap, j2_cap, n, target, visited.copy(), path):
                    return True

    # Backtrack if dead end is reached
    path.pop()
    return False

# Main Execution
j1_c = int(input("Enter jug1 cap: "))
j2_c = int(input("Enter jug2 cap: "))
target = int(input("Enter target: "))

if if_possible(j1_c, j2_c, target):
    start = (0, 0)
    if not w_jug(j1_c, j2_c, start, target):
        print("No solution")
else:
    print("Not possible")