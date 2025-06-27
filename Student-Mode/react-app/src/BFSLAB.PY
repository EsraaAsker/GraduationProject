import networkx as nx  
import matplotlib.pyplot as plt  
from collections import deque

# تعريف الجراف
graph = {
    'Start': ['A', 'B', 'D'],
    'A': ['C'],
    'B': ['D'],
    'C': ['G' , 'D'],
    'D': [ 'G'],
    'G': []
}

# رسم الجراف باستخدام NetworkX
def draw_graph(graph):
    G = nx.DiGraph()
    for node in graph:
        for neighbor in graph[node]:
            G.add_edge(node, neighbor)

    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, arrows=True, node_color='lightblue', node_size=2000, font_size=14)
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): '' for u, v in G.edges()})
    plt.title("Graph from Start to G")
    plt.show()

# BFS لإيجاد المسار وتوليد الجدول
def bfs_path_with_table(graph, start, goal):
    queue = deque([[start]])
    visited = set([start])
    table = []  # جدول لحفظ الخطوات
    while queue:
        path = queue.popleft()
        node = path[-1]
        table.append({
            "Current Node": node,
            "Path": path.copy(),
            "Queue": list(queue)
        })
        if node == goal:
            return path, table
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None, table

# تشغيل
if __name__ == "__main__":
    draw_graph(graph)
    path, steps = bfs_path_with_table(graph, 'Start', 'G')

    print("\n---  BFS steps Table ---")
    for i, step in enumerate(steps):
        print(f" Step {i+1}: Node = {step['Current Node']}, Path = {step['Path']}, Queue = {[list(p) for p in step['Queue']]}")

    if path:
        print("\n path from 'S' to 'G' as array:", path)
    else:
        print("مفيش مسار من S لـ G")