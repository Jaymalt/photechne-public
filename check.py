"""Run python3 check.py to enumerate all orders. Times are minutes from noon."""
from itertools import permutations

duration = {"A": 10, "B": 20, "C": 30}
deadline = 30

def evaluate(order):
    elapsed = 0
    finished = {}
    for test in order:
        elapsed += duration[test]
        finished[test] = elapsed
    return finished["C"], sum(finished.values())

if __name__ == "__main__":
    feasible = []
    for order in permutations(duration):
        end_c, total = evaluate(order)
        name = "".join(order)
        print(f"{name}  C finishes +{end_c} min  total wait {total} min  "
              f"meets deadline: {end_c <= deadline}")
        if end_c <= deadline:
            feasible.append((total, name))
    best = min(feasible, default=None)
    print("Best feasible order:", best[1] if best else "none")
