import random
from wsi_graph import WSIHexGraph

def test_walks():
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    print("Building WSI Hex Graph on a 40x40 sample region...")
    graph_builder = WSIHexGraph(wsi_path, patch_size=224, start_col=200, start_row=150, max_cols=40, max_rows=40)
    graph_builder.build_graph()
    
    nodes = list(graph_builder.graph.nodes())
    if not nodes:
        print("No valid nodes found!")
        return

    print("\n--- Starting Random Walk Generation Test ---")
    for i in range(5):
        start_node = random.choice(nodes)
        
        # Testing random walks of 30 to 50 nodes length
        walk = graph_builder.generate_random_walk(start_node, min_length=30, max_length=50)
        
        # Verification: Check for immediate backtracking (i.e. going A -> B -> A)
        backtracked = False
        for j in range(2, len(walk)):
            if walk[j] == walk[j-2]:
                backtracked = True
                break
                
        # Verification: Check number of unique nodes to see if it crossed itself
        unique_nodes = len(set(walk))
        
        print(f"Walk {i+1}:")
        print(f" - Start Node: {start_node}")
        print(f" - Walk Length: {len(walk)}")
        print(f" - Unique Nodes Visited: {unique_nodes} (Shows it can safely cross itself)")
        print(f" - Immediate Backtracking Allowed: {backtracked}")
        print(f" - Path Preview: {walk[:5]} ... {walk[-5:]}")
        print("-" * 50)

if __name__ == "__main__":
    test_walks()
