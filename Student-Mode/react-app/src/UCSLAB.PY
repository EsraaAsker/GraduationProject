import networkx as nx
import matplotlib.pyplot as plt

# تعريف الجراف بالمصاريف (التكلفة)
graph = {
    'Start': [('A', 2), ('B', 3), ('D', 5)],
    'A': [('C', 4)],
    'B': [('D', 4)],
    'C': [('D', 1),('G', 2)],
    'D': [('G', 5)],
    'G': []
}

# دالة رسم الجراف
def draw_graph(graph):
    G = nx.DiGraph()
    for node in graph:
        for neighbor, cost in graph[node]:
            G.add_edge(node, neighbor, weight=cost)
    
    pos = nx.spring_layout(G)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    
    nx.draw(G, pos, with_labels=True, arrows=True,
            node_color='lightblue', node_size=2000, font_size=14)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Graph from Start to G (Uniform Cost Search)")
    plt.show()

# دالة حساب تكلفة أي مصار
def path_cost(path):
    total_cost = 0
    for node, cost in path:
        total_cost += cost
    return total_cost

# دالة Uniform Cost Search
def ucs(graph, start, goal):
    visited = []
    queue = [[(start, 0)]]
    table = []

    while queue:
        queue.sort(key=path_cost)  # نرتب حسب اقل تكلفة
        path = queue.pop(0)  # ناخد المصار الاقل
        node = path[-1][0]

        if node in visited:
            continue
        
        visited.append(node)

        table.append({
            "Current Node": node,
            "Path": [(n, c) for n, c in path],
            "Priority Queue": [[(n, c) for n, c in p] for p in queue]
        })

        if node == goal:
            return path, table
        
        for (neighbor, cost) in graph.get(node, []):
            new_path = path.copy()
            new_path.append((neighbor, cost))
            queue.append(new_path)
    
    return None, table

# تشغيل البرنامج
if __name__ == "__main__":
    draw_graph(graph)
    path, table = ucs(graph, 'Start', 'G')

    if path:
        print("\nSolution Path:")
        print([node for node, cost in path])
        print("Cost of Solution:", path_cost(path))
    else:
        print("No path found.")

    print("\nSteps:")
    for step in table:
        print(step)