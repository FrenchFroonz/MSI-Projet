import os
import random
from wsi_graph import WSIHexGraph

def test_json():
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    json_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.geojson"
    
    print("Building full WSI Graph (with fast mask)...")
    graph_builder = WSIHexGraph(wsi_path, patch_size=224)
    graph_builder.build_graph()
    
    print("Loading JSON Annotations...")
    graph_builder.load_annotations(json_path)
    
    # Tag nodes
    graph_builder.tag_nodes_with_annotations()
    
    # Check classes
    class_counts = {}
    for nid, data in graph_builder.graph.nodes(data=True):
        label = data.get('label', 'unlabeled')
        class_counts[label] = class_counts.get(label, 0) + 1
        
    print("\nNode labeling results:")
    for label, count in class_counts.items():
        print(f" - {label}: {count} patches")

    # Pick a random tumor node to start a walk (assuming 'Tumor' exists)
    tumor_nodes = [nid for nid, data in graph_builder.graph.nodes(data=True) if data.get('label') == 'Tumor']
    if tumor_nodes:
        start_node = random.choice(tumor_nodes)
        print(f"\nGenerating a random walk constrained inside 'Tumor' starting at Node {start_node}...")
        walk = graph_builder.generate_random_walk(start_node, min_length=30, max_length=50, constraint_label='Tumor')
        
        # Verify
        labels = [graph_builder.graph.nodes[n].get('label') for n in walk]
        print(f"Generated Walk of length {len(walk)}")
        print(f"Unique classes in path: {set(labels)} (Should be strictly {{'Tumor'}})")
    else:
        print("\nCould not find any nodes labeled 'Tumor' to test walking constraint.")
        
if __name__ == "__main__":
    test_json()
