graph = {
    "a": {"b": 7, "c": 3},
    "b": {"a": 7, "c": 1, "d": 5},
    "c": {"a": 2, "b": 4, "d": 6},
    "d": {"b": 9, "c": 7}
}

start = "a"
dist = {x: float("inf") for x in graph}
dist[start] = 0

visited = []

while len(visited) < len(graph):
    current = None

    for x in graph:
        if x not in visited:
            if current is None or dist[x] < dist[current]:
                current = x

    visited.append(current)

    for neighbor in graph[current]:
        new_dist = dist[current] + graph[current][neighbor]

        if new_dist < dist[neighbor]:
            dist[neighbor] = new_dist

print("Найкоротші відстані:")
for x in dist:
    print(x, "-", dist[x])
