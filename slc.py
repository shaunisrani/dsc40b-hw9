import dsc40graph

def slc(graph, d, k):
    """
    Performs single linkage clustering using Kruskal's algorithm.
    Returns a frozenset of k frozensets.
    """
    # 1. Collect all edges and sort them by distance
    edges = []
    for u in graph.nodes:
        for v in graph.neighbors(u):
            if u < v:  # Avoid duplicates for undirected graph
                edges.append((u, v))
                
    # Sort edges by the distance function d
    sorted_edges = sorted(edges, key=lambda edge: d(edge))
    
    # 2. Initialize Disjoint Set (Union-Find)
    # Map each node to its parent; initially self.
    parent = {node: node for node in graph.nodes}
    
    def find(node):
        # Path compression
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]
    
    def union(u, v):
        root_u = find(u)
        root_v = find(v)
        if root_u != root_v:
            parent[root_u] = root_v
            return True
        return False

    # 3. Current number of clusters starts at number of nodes
    num_clusters = len(graph.nodes)
    
    # 4. Iterate through sorted edges (Kruskal's)
    # Stop when we have exactly k clusters
    for u, v in sorted_edges:
        if num_clusters == k:
            break
        if union(u, v):
            num_clusters -= 1
            
    # 5. Group nodes by their root leader to form clusters
    clusters = {}
    for node in graph.nodes:
        root = find(node)
        if root not in clusters:
            clusters[root] = []
        clusters[root].append(node)
        
    # 6. Convert to frozenset of frozensets
    result = set()
    for root in clusters:
        result.add(frozenset(clusters[root]))
        
    return frozenset(result)