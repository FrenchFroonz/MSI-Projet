import os
from PIL import Image, ImageDraw
from wsi_graph import WSIHexGraph

def generate_overlay(wsi_path, output_path, downsample_factor=32):
    """
    Generates a low-resolution thumbnail of the WSI and draws the Graph network on top
    to visually verify that patches align with the tissue.
    """
    if not os.path.exists(wsi_path):
        print(f"Error: WSI file not found at {wsi_path}")
        return

    print("Initializing WSI processing...")
    # Build graph for the ENTIRE slide (no start_col, no max_cols bounds)
    graph_builder = WSIHexGraph(wsi_path, patch_size=224)
    graph_builder.build_graph()
    
    # 1. Get Thumbnail
    print(f"Generating thumbnail at 1/{downsample_factor} scale...")
    thumb_width = graph_builder.width // downsample_factor
    thumb_height = graph_builder.height // downsample_factor
    thumbnail = graph_builder.slide.get_thumbnail((thumb_width, thumb_height))
    
    # 2. Draw Graph Overlay
    draw = ImageDraw.Draw(thumbnail)
    
    print("Drawing nodes and edges...")
    nodes = list(graph_builder.graph.nodes(data=True))
    
    # Draw Edges first so they appear under nodes
    for u, v in graph_builder.graph.edges():
        u_data = graph_builder.graph.nodes[u]
        v_data = graph_builder.graph.nodes[v]
        
        # Scale coordinates down
        u_cx = u_data['cx'] / downsample_factor
        u_cy = u_data['cy'] / downsample_factor
        v_cx = v_data['cx'] / downsample_factor
        v_cy = v_data['cy'] / downsample_factor
        
        draw.line([(u_cx, u_cy), (v_cx, v_cy)], fill="blue", width=1)
        
    # Draw Nodes
    radius = max(1, 224 / downsample_factor / 4) # Small dot representing the center of the patch
    for nid, data in nodes:
        cx = data['cx'] / downsample_factor
        cy = data['cy'] / downsample_factor
        
        # Draw a small red circle for the node
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill="red")
        
    print(f"Saving overlay to {output_path}")
    thumbnail.save(output_path, "JPEG")
    print("Done!")

if __name__ == "__main__":
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    output_path = "/Users/franz/Documents/Code/MSI/Franz_MSI/wsi_graph_overlay.jpg"
    generate_overlay(wsi_path, output_path)
