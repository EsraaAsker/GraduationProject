def ucs(graph, start, goal):
    visited = []
    queue = [[(start, 0)]]

    while queue:
        queue.sort(key=path_cost)
        path = queue.pop(0)
        node = path[-1][0]  
        if node in visited:
            continue
        visited.append(node)
        if node == goal:
            return path
        else:
            adjacent_nodes = graph.get(node, [])
            for (node2, cost) in adjacent_nodes:
                new_path = path.copy()
                new_path.append((node2, cost))
                queue.append(new_path)
def path_cost(path):
    total = 0
    for (node, cost) in path:
        total += cost
    return total
graph = {
    'S': [('A', 2), ('B', 3), ('D', 5)],
    'A': [('C', 4)],
    'B': [('D', 4)],
    'C': [('G', 2)],
    'D': [('G', 5)],
    'G': []
}
solution = ucs(graph, 'S', 'G')
print('Solution is:', solution)
print('Cost of Solution is:', path_cost(solution))