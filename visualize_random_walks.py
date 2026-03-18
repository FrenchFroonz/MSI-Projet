import os
import random
from PIL import Image, ImageDraw
from wsi_graph import WSIHexGraph

def generate_walks_overlay(wsi_path, output_path, num_walks=10, downsample_factor=32):
    if not os.path.exists(wsi_path):
        print(f"Error: WSI file not found at {wsi_path}")
        return

    print("Initializing WSI processing and building full graph...")
    # Build full graph traversing the entire slide dynamically
    graph_builder = WSIHexGraph(wsi_path, patch_size=224)
    graph_builder.build_graph()
    
    nodes = list(graph_builder.graph.nodes())
    if not nodes:
        print("No valid nodes found!")
        return

    # 1. Get Thumbnail
    print(f"Generating thumbnail at 1/{downsample_factor} scale...")
    thumb_width = graph_builder.width // downsample_factor
    thumb_height = graph_builder.height // downsample_factor
    thumbnail = graph_builder.slide.get_thumbnail((thumb_width, thumb_height)).convert("RGBA")
    
    # 2. Draw Base Graph Overlay (Faint Background)
    draw = ImageDraw.Draw(thumbnail, 'RGBA')
    
    print("Drawing background nodes and edges faintly...")
    # Faint edges
    for u, v in graph_builder.graph.edges():
        u_data = graph_builder.graph.nodes[u]
        v_data = graph_builder.graph.nodes[v]
        
        u_cx = u_data['cx'] / downsample_factor
        u_cy = u_data['cy'] / downsample_factor
        v_cx = v_data['cx'] / downsample_factor
        v_cy = v_data['cy'] / downsample_factor
        
        # Very light blue line for the network
        draw.line([(u_cx, u_cy), (v_cx, v_cy)], fill=(100, 100, 255, 30), width=1)
        
    # Faint nodes
    radius = max(1, 224 / downsample_factor / 4)
    for nid in nodes:
        data = graph_builder.graph.nodes[nid]
        cx = data['cx'] / downsample_factor
        cy = data['cy'] / downsample_factor
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=(200, 200, 200, 50))
        
    # 3. Generate and Draw 10 Random Walks
    print(f"Generating {num_walks} random walks and drawing them...")
    colors = [
        (255, 0, 0, 255),    # Red
        (0, 255, 0, 255),    # Green
        (0, 0, 255, 255),    # Blue
        (255, 255, 0, 255),  # Yellow
        (255, 0, 255, 255),  # Magenta
        (0, 255, 255, 255),  # Cyan
        (255, 128, 0, 255),  # Orange
        (128, 0, 255, 255),  # Purple
        (0, 255, 128, 255),  # Spring Green
        (255, 0, 128, 255),  # Pink
    ]
    
    for i in range(num_walks):
        start_node = random.choice(nodes)
        walk = graph_builder.generate_random_walk(start_node, min_length=30, max_length=50, sharp_turn_weight=0.0)
        
        color = colors[i % len(colors)]
        print(f"Drawing Walk {i+1} (Length: {len(walk)} nodes)")
        
        # Draw the walk path
        for j in range(len(walk) - 1):
            u = walk[j]
            v = walk[j+1]
            u_data = graph_builder.graph.nodes[u]
            v_data = graph_builder.graph.nodes[v]
            
            u_cx = u_data['cx'] / downsample_factor
            u_cy = u_data['cy'] / downsample_factor
            v_cx = v_data['cx'] / downsample_factor
            v_cy = v_data['cy'] / downsample_factor
            
            draw.line([(u_cx, u_cy), (v_cx, v_cy)], fill=color, width=3)
            # Draw a slightly larger dot for the exact step points
            draw.ellipse([v_cx - radius, v_cy - radius, v_cx + radius, v_cy + radius], fill=color)
            
        # Draw an extra large white dot with colored outline for the start node
        start_cx = graph_builder.graph.nodes[start_node]['cx'] / downsample_factor
        start_cy = graph_builder.graph.nodes[start_node]['cy'] / downsample_factor
        draw.ellipse([start_cx - radius*2.5, start_cy - radius*2.5, start_cx + radius*2.5, start_cy + radius*2.5], fill=(255, 255, 255, 255), outline=color, width=2)

    print(f"Saving random walks overlay to {output_path}")
    # Convert RGBA back to RGB for JPEG format
    thumbnail = thumbnail.convert("RGB")
    thumbnail.save(output_path, "JPEG")
    print("Done!")

if __name__ == "__main__":
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    output_path = "/Users/franz/Documents/Code/MSI/Franz_MSI/random_walks_overlay.jpg"
    generate_walks_overlay(wsi_path, output_path, num_walks=10, downsample_factor=16)
