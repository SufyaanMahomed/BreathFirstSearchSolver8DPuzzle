import random
import time
import statistics
import matplotlib.pyplot as plt
from collections import deque

GOAL = "12345678#"

neighbors = {
    0: (1, 3),
    1: (0, 2, 4),
    2: (1, 5),
    3: (0, 4, 6),
    4: (1, 3, 5, 7),
    5: (2, 4, 8),
    6: (3, 7),
    7: (4, 6, 8),
    8: (5, 7),
}

# --------------------------
# State generator (exact depth)
# --------------------------
def generate_state_at_depth(k):
    """Generate a puzzle exactly k moves away from the GOAL state."""
    if k == 0:
        return GOAL

    q = deque([GOAL])
    dist = {GOAL: 0}
    states_at_depth_k = []

    while q:
        cur = q.popleft()
        d = dist[cur]
        if d == k:
            states_at_depth_k.append(cur)
            continue
        if d > k:
            break

        z = cur.index('#')
        for nb in neighbors[z]:
            lst = list(cur)
            lst[z], lst[nb] = lst[nb], lst[z]
            nxt = ''.join(lst)
            if nxt not in dist:
                dist[nxt] = d + 1
                q.append(nxt)

    if not states_at_depth_k:
        raise ValueError(f"No states at depth {k}")
    return random.choice(states_at_depth_k)

# --------------------------
# BFS solver (instrumented)
# --------------------------
def bfs(start, goal=GOAL):
    """BFS returning (cost, nodes_expanded, elapsed_time)."""
    start_time = time.time()
    if start == goal:
        return (0, 0, 0.0)
    
    q = deque([start])
    dist = {start: 0}
    expanded = 0
    
    while q:
        cur = q.popleft()
        expanded += 1
        d = dist[cur]
        z = cur.index('#')
        for nb in neighbors[z]:
            lst = list(cur)
            lst[z], lst[nb] = lst[nb], lst[z]
            nxt = ''.join(lst)
            if nxt not in dist:
                if nxt == goal:
                    elapsed = time.time() - start_time
                    return (d + 1, expanded, elapsed)
                dist[nxt] = d + 1
                q.append(nxt)
    
    elapsed = time.time() - start_time
    return (-1, expanded, elapsed)  # should not happen

# --------------------------
# Experiment runner
# --------------------------
def experiment(depths, trials=5, output_file="results.txt"):
    """Run BFS experiments for different k values and save to file."""
    results = {}
    with open(output_file, "w") as f:
        header = "Depth\tTimeMean\tTime±2std\tSpaceMean\tSpace±2std\n"
        f.write(header)
        print(header.strip())
        
        for k in depths:
            times = []
            spaces = []
            for _ in range(trials):
                puzzle = generate_state_at_depth(k)
                _, expanded, elapsed = bfs(puzzle, GOAL)
                times.append(elapsed)
                spaces.append(expanded)

            t_mean = statistics.mean(times)
            t_std2 = 2 * statistics.pstdev(times)
            s_mean = statistics.mean(spaces)
            s_std2 = 2 * statistics.pstdev(spaces)

            results[k] = {
                "time_mean": t_mean,
                "time_std2": t_std2,
                "space_mean": s_mean,
                "space_std2": s_std2,
            }

            line = f"{k}\t{t_mean:.6f}\t±{t_std2:.6f}\t{s_mean:.1f}\t±{s_std2:.1f}\n"
            f.write(line)
            print(line.strip())
    return results

# --------------------------
# Plotting
# --------------------------
def plot_results(results):
    ks = sorted(results.keys())
    time_means = [results[k]["time_mean"] for k in ks]
    space_means = [results[k]["space_mean"] for k in ks]

    plt.figure(figsize=(12,5))

    # Time plot
    plt.subplot(1,2,1)
    plt.plot(ks, time_means, '-o')
    plt.xlabel("Solution depth (k)")
    plt.ylabel("Time (seconds)")
    plt.title("BFS Time Complexity")

    # Space plot
    plt.subplot(1,2,2)
    plt.plot(ks, space_means, '-o')
    plt.xlabel("Solution depth (k)")
    plt.ylabel("Nodes expanded")
    plt.title("BFS Space Complexity")

    plt.tight_layout()
    plt.show()

# --------------------------
# Main
# --------------------------
if __name__ == "__main__":
    depths = [5, 10, 15, 20, 25, 30]  # must be <= 31
    results = experiment(depths, trials=5, output_file="results.txt")
    plot_results(results)
