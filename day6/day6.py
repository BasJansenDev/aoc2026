from collections import defaultdict, deque


def main():
    input = open('input').read().split('\n')
    graph = defaultdict(set)
    for line in input:
        node,connections = line.split('-')
        for connection in connections.split(','):
            graph[node].add(connection)
            graph[connection].add(node)
    corners = [node for node, edges in graph.items() if len(edges) == 2]
    first_start = corners.pop()
    first_search = bfs(first_start,graph)
    max_distance = int(max(first_search.values()))
    first_keys = [k for k, v in first_search.items() if v == max_distance // 2]
    corners.remove(max(first_search, key=first_search.get))
    second_start = corners[0]
    second_search = bfs(second_start,graph)
    second_keys = [k for k, v in second_search.items() if v == max_distance // 2]
    return set(first_keys) & set(second_keys)


def bfs(start, graph):
    queue =  deque([start])
    visited = {start : 0}
    while queue:
        node = queue.popleft()
        neighbors = graph[node]
        for neighbor in neighbors:
            if neighbor not in visited:
                visited[neighbor] = visited[node] + 1
                queue.append(neighbor)
    return visited
print(main())