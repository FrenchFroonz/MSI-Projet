import os
from wsi_graph import WSIHexGraph

def main():
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    
    if not os.path.exists(wsi_path):
        print(f"Error: WSI file not found at {wsi_path}")
        return
        
    print(f"Loading WSI: {wsi_path}")
    
    # Initialize the graph deeper in the slide to find non-white tissue
    # This will process up to 2500 patches.
    graph_builder = WSIHexGraph(wsi_path, patch_size=224, start_col=200, start_row=150, max_cols=50, max_rows=50)
    
    # Run the build process
    graph_builder.build_graph()
    
    # Inspect a few nodes and their neighbors
    nodes = list(graph_builder.graph.nodes(data=True))
    if not nodes:
        print("No valid patches found in the tested region (might be all white background).")
        return
        
    print(f"Successfully created a graph with {len(nodes)} valid patches in the 30x30 region.")
    
    # Print the first node details and its neighbors
    first_node_id, first_node_data = nodes[0]
    print(f"\nSample Node {first_node_id} Data: {first_node_data}")
    
    neighbors = list(graph_builder.graph.neighbors(first_node_id))
    print(f"Node {first_node_id} has {len(neighbors)} neighbors: {neighbors}")
    
    # Testing coordinate mapping
    cx, cy = first_node_data['cx'], first_node_data['cy']
    mapped_node = graph_builder.spatial_to_node(cx, cy)
    print(f"Spatial mapping test: ({cx}, {cy}) maps to Node ID {mapped_node} (Expected: {first_node_id})")

    # Testing Dino Chessboard mapping assumption
    # chess_c = first_node_data['c'], chess_r = first_node_data['r']
    dino_mapped = graph_builder.chess_to_brick_mapping(first_node_data['c'], first_node_data['r'])
    print(f"Dino Chessboard mapped Node: {dino_mapped}")

if __name__ == "__main__":
    main()
