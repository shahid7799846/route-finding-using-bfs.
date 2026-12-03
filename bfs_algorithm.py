
from collections import deque

def bfs_shortest_path(graph, start, destination):

    queue = deque([[start]])
    visited = {start}
    traversal = []

    while queue:

        path = queue.popleft()
        current = path[-1]

        traversal.append(current)

        if current == destination:
            return path, traversal

        for neighbour in graph[current]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(
                    path + [neighbour]
                )

    return None, traversal
