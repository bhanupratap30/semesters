3.	Implement Best first search on a given problem.

import heapq

def best_first_search(graph, start, goal, heuristic):
    # Priority Queue (min-heap) to store nodes with priority as heuristic cost
    pq = []
    heapq.heappush(pq, (heuristic[start], start))  # (priority, node)
    visited = set()  # To track visited nodes
    parent = {start: None}  # To reconstruct the path

    while pq:
        _, current = heapq.heappop(pq)  # Get the node with the lowest heuristic

        # If goal is reached, reconstruct the path
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]  # Reverse the path to get start -> goal

        # Mark the current node as visited
        if current in visited:
            continue
        visited.add(current)

        # Explore neighbors
        for neighbor in graph[current]:
            if neighbor not in visited:
                parent[neighbor] = current
                heapq.heappush(pq, (heuristic[neighbor], neighbor))

    return None  # If no path is found

# Example graph (adjacency list)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Example heuristic (estimated cost to goal)
heuristic = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 2,
    'E': 1,
    'F': 0  # Goal node has a heuristic cost of 0
}

# Test the algorithm
start_node = 'A'
goal_node = 'F'
path = best_first_search(graph, start_node, goal_node, heuristic)
if path:
    print(f"Path from {start_node} to {goal_node}: {path}")
else:
    print(f"No path found from {start_node} to {goal_node}.")
Example Output
For the graph and heuristic:
    A(6)
   /   \
  B(4)  C(5)
 / \      \
D(2) E(1)  F(0)
     \    /
      F(0)

Path from A to F: ['A', 'B', 'E', 'F']

Explanation of the Code
1.	Priority Queue:
o	The priority queue (heapq) stores nodes along with their heuristic values.
o	The node with the smallest heuristic value is dequeued first.
2.	Visited Set:
o	Ensures nodes are not revisited, avoiding infinite loops.
3.	Parent Dictionary:
o	Keeps track of the node's predecessor for reconstructing the path.
4.	Heuristic Function:
o	An estimate of the cost from the current node to the goal.
o	A smaller heuristic value implies higher priority for exploration.
5.	Path Reconstruction:
o	When the goal node is reached, the path is reconstructed by parent pointers.
