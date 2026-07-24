from collections import deque

def water_jug_bfs(capacity1, capacity2, target):
    # States are (amount1, amount2)
    start = (0, 0)
    visited = set()
    queue = deque([(start, [])])  # (state, path)
    visited.add(start)

    while queue:
        (a, b), path = queue.popleft()

        # Check if target reached
        if a == target or b == target:
            return path

        # Possible actions
        actions = [
            ("Fill jug 1", (capacity1, b)),
            ("Fill jug 2", (a, capacity2)),
            ("Empty jug 1", (0, b)),
            ("Empty jug 2", (a, 0)),
            ("Pour jug 1 to jug 2", pour(a, b, capacity2)),
            ("Pour jug 2 to jug 1", pour(b, a, capacity1, reverse=True))
        ]

        for action, new_state in actions:
            if new_state not in visited:
                visited.add(new_state)
                new_path = path + [action]
                queue.append((new_state, new_path))

    return None  # No solution

def pour(from_amount, to_amount, to_capacity, reverse=False):
    pour_amount = min(from_amount, to_capacity - to_amount)
    new_from = from_amount - pour_amount
    new_to = to_amount + pour_amount
    if reverse:
        return (new_to, new_from)
    else:
        return (new_from, new_to)

def main():
    # Example: jugs of 4 and 3 liters, target 2 liters
    capacity1 = 4
    capacity2 = 3
    target = 2

    solution = water_jug_bfs(capacity1, capacity2, target)
    if solution:
        print("Solution found:")
        for step in solution:
            print(step)
    else:
        print("No solution found")

if __name__ == "__main__":
    main()
