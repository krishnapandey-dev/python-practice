"""Practice: Graph breadth first search."""

from collections import deque

def bfs(graph, start):
    queue, seen, order = deque([start]), {start}, []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order

graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: []}
assert bfs(graph, 0) == [0, 1, 2, 3]
assert bfs(graph, 4) == [4]

print("PASS: Graph breadth first search")
