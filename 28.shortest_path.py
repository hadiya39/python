# find shortest path in graph using any method

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

def dijkstra(graph, start):
    visited = []
    distance = {}

    for node in graph:
        distance[node] = float('inf')

    distance[start] = 0

    while len(visited) < len(graph):
        min_node = None

        for node in graph:
            if node not in visited:
                if min_node is None or distance[node] < distance[min_node]:
                    min_node = node

        visited.append(min_node)

        for neighbor in graph[min_node]:
            new_dist = distance[min_node] + graph[min_node][neighbor]
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist

    return distance


start_node = 'A'
result = dijkstra(graph, start_node)

print("Shortest distance from", start_node)
for node in result:
    print(node, "=", result[node])
