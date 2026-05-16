# TASK FOUR – SEARCH AND OPTIMIZATION

from collections import deque  # deque gives efficient O(1) pops from the front (used in BFS)

# GRAPH DEFINITION

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': [],
    'F': ['I'],
    'G': [],
    'H': [],
    'I': []  # This will be our goal node
}

# Visual representation of the graph:
#
#            A          <- Start node
#          /   \
#         B     C
#        / \   / \
#       D   E F   G
#       |     |
#       H     I        <- Goal node

#BREADTH-FIRST SEARCH (BFS)

def bfs(graph, start, goal):
    print("\n" + "=" * 60)
    print("       BREADTH-FIRST SEARCH (BFS)")
    print("=" * 60)
    print(f"  Start Node : {start}")
    print(f"  Goal  Node : {goal}")
    print("-" * 60)

    # The queue stores full paths (not just nodes)
    queue = deque([[start]])
    visited = set()
    visited.add(start)

    step = 1

    while queue:
        current_path = queue.popleft()      
        current_node = current_path[-1]

        print(f"  Step {step:>2}: Exploring node '{current_node}' | Path so far: {' -> '.join(current_path)}")
        step += 1

        # Goal check
        if current_node == goal:
            print("-" * 60)
            print(f"  Goal '{goal}' FOUND!")
            print(f"  Path   : {' -> '.join(current_path)}")
            print(f"  Length : {len(current_path) - 1} edge(s)")
            print("=" * 60)
            return current_path

        # Expand neighbours
        for neighbour in graph[current_node]:
            if neighbour not in visited:
                visited.add(neighbour)
                new_path = current_path + [neighbour]
                queue.append(new_path)

    print(f"  Goal '{goal}' NOT reachable from '{start}'.")
    print("=" * 60)
    return None


# SECTION 2: DEPTH-FIRST SEARCH (DFS)
def dfs(graph, start, goal):
    print("\n" + "=" * 60)
    print("       DEPTH-FIRST SEARCH (DFS)")
    print("=" * 60)
    print(f"  Start Node : {start}")
    print(f"  Goal  Node : {goal}")
    print("-" * 60)

    # The stack stores full paths (not just nodes)
    stack = [[start]]
    visited = set()
    visited.add(start)

    step = 1

    while stack:
        current_path = stack.pop()           # LIFO — take from the top
        current_node = current_path[-1]

        print(f"  Step {step:>2}: Exploring node '{current_node}' | Path so far: {' -> '.join(current_path)}")
        step += 1

        # Goal check
        if current_node == goal:
            print("-" * 60)
            print(f"  Goal '{goal}' FOUND!")
            print(f"  Path   : {' -> '.join(current_path)}")
            print(f"  Length : {len(current_path) - 1} edge(s)")
            print("=" * 60)
            return current_path

        # Expand neighbours (reversed to maintain left-to-right order)
        for neighbour in reversed(graph[current_node]):
            if neighbour not in visited:
                visited.add(neighbour)
                new_path = current_path + [neighbour]
                stack.append(new_path)

    print(f"  Goal '{goal}' NOT reachable from '{start}'.")
    print("=" * 60)
    return None


# SECTION 3: COMPARISON SUMMARY

def compare_results(bfs_path, dfs_path):
    print("\n" + "=" * 60)
    print("           COMPARISON SUMMARY")
    print("=" * 60)
    bfs_str = ' -> '.join(bfs_path) if bfs_path else "No path found"
    dfs_str = ' -> '.join(dfs_path) if dfs_path else "No path found"
    bfs_len = str(len(bfs_path) - 1) + " edge(s)" if bfs_path else "N/A"
    dfs_len = str(len(dfs_path) - 1) + " edge(s)" if dfs_path else "N/A"

    print(f"  {'Algorithm':<12} {'Path':<35} {'Length'}")
    print(f"  {'-'*12} {'-'*35} {'-'*8}")
    print(f"  {'BFS':<12} {bfs_str:<35} {bfs_len}")
    print(f"  {'DFS':<12} {dfs_str:<35} {dfs_len}")
    print("=" * 60)
    print("\n  KEY DIFFERENCES:")
    print("  BFS -> always finds the SHORTEST path (fewest edges)")
    print("  DFS -> may find a longer path; uses less memory")
    print("=" * 60)


# MAIN — entry point
if __name__ == "__main__":
    START_NODE = 'A'
    GOAL_NODE  = 'I'

    bfs_result = bfs(graph, START_NODE, GOAL_NODE)
    dfs_result = dfs(graph, START_NODE, GOAL_NODE)
    compare_results(bfs_result, dfs_result)