def dfs(graph, start, goal):
    visited = []               
    stack = [[start]]          
    while stack:
        path = stack.pop()    
        node = path[-1]       
        if node in visited:
            continue           
        visited.append(node)   
        if node == goal:
            return path            
        adjacent_nodes = graph.get(node, [])
        for neighbor in adjacent_nodes:
            new_path = path.copy()
            new_path.append(neighbor)
            stack.append(new_path)
    return None  
graph = {
    'S': ['A', 'B', 'D'],
    'A': ['C'],
    'B': ['D'],
    'C': ['G'],
    'D': ['G'],
    'G': []
}
solution = dfs(graph, 'S', 'G')
print("Solution is", solution)