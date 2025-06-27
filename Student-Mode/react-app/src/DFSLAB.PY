import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# تعريف الجراف كمخطط موجه
graph = {
    'Start': ['A', 'B', 'D'],
    'A': ['C'],
    'B': ['D'],
    'C': ['G' ,'D'],
    'D': [ 'G'],
    'G': []
}

# دالة رسم الجراف
def draw_graph(graph):
    G = nx.DiGraph()
    for node in graph:
        for neighbor in graph[node]:
            G.add_edge(node, neighbor)
    
    pos = nx.spring_layout(G)  # تنسيق الشكل
    nx.draw(G, pos, with_labels=True, arrows=True,
            node_color='lightblue', node_size=2000, font_size=14)
    nx.draw_networkx_edge_labels(G, pos,
            edge_labels={(u, v): '' for u, v in G.edges()})
    plt.title("Graph from Start to G (DFS)")
    plt.show()

# دالة DFS مع جدول تتبع الخطوات
def dfs_path_with_table(graph, start, goal):
    stack = [[start]]
    visited = []
    table = []

    while stack:
            path = stack.pop()
            node = path[-1]

            if node  in visited:
               continue
            visited.append(node)
            table.append({
                "Current Node": node,
                "Path": list(path),
                "Stack": list(stack)
            })
            if node == goal:
                return path, table
            else:
                adjacent_nodes = graph.get(node, [])
                for neighbor in (adjacent_nodes):  # نستخدم reversed للحفاظ على ترتيب صحيح
                    new_path = path.copy()
                    new_path.append(neighbor)
                    stack.append(new_path)


# تشغيل البرنامج
if __name__ == "__main__":
    draw_graph(graph)
    path, table = dfs_path_with_table(graph, 'Start', 'G')

    print("Solution is:", path)
    print("\nSteps:")
    for step in table:
        print(step)