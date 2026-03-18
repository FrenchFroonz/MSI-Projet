import os
from PIL import Image
from wsi_graph import WSIHexGraph

def export_tile_samples(wsi_path, output_dir_valid, output_dir_invalid, max_samples=5):
    if not os.path.exists(wsi_path):
        print(f"Error: WSI file not found at {wsi_path}")
        return
        
    os.makedirs(output_dir_valid, exist_ok=True)
    os.makedirs(output_dir_invalid, exist_ok=True)
    
    # Initialize we will use the same region as our test (start_col=200, start_row=150)
    # We will also test near the corner (start_col=0, start_row=0) to guarantee finding white space
    
    graph_builder = WSIHexGraph(wsi_path, patch_size=224)
    
    valid_count = 0
    invalid_count = 0
    
    print(f"Scanning for patches to export...")

    # Grab invalid white patches from a wider margin region (stride by 5 to get diverse corners)
    for c in range(0, 50, 5):
        if invalid_count >= max_samples:
            break
        x = c * graph_builder.patch_size
        for r in range(0, 50, 5):
            if invalid_count >= max_samples:
                break
            y = r * graph_builder.patch_size
            if c % 2 == 1:
                y += graph_builder.half_patch
                
            region = graph_builder.slide.read_region((x, y), 0, (graph_builder.patch_size, graph_builder.patch_size)).convert("RGB")
            import numpy as np
            img_array = np.array(region)
            
            # Since the new whole-slide mask is highly optimized, the base `_is_valid_patch` 
            # uses the old slow method, but it is acceptable for only 16 patches.
            if not graph_builder._is_valid_patch(img_array):
                region.save(os.path.join(output_dir_invalid, f"invalid_c{c}_r{r}.jpg"), "JPEG")
                invalid_count += 1
                
    # Grab valid patches from deeper inside the tissue with a wider stride for diversity
    for c in range(150, 300, 8):
        if valid_count >= max_samples:
            break
        x = c * graph_builder.patch_size
        for r in range(150, 300, 8):
            if valid_count >= max_samples:
                break
            y = r * graph_builder.patch_size
            if c % 2 == 1:
                y += graph_builder.half_patch
                
            region = graph_builder.slide.read_region((x, y), 0, (graph_builder.patch_size, graph_builder.patch_size)).convert("RGB")
            import numpy as np
            img_array = np.array(region)
            
            if graph_builder._is_valid_patch(img_array):
                # Double check we don't save completely black patches if we fall off the edge
                if np.mean(img_array) > 10:
                    region.save(os.path.join(output_dir_valid, f"valid_c{c}_r{r}.jpg"), "JPEG")
                    valid_count += 1
                
    print(f"Exported {valid_count} valid tiles to '{output_dir_valid}'")
    print(f"Exported {invalid_count} invalid tiles to '{output_dir_invalid}'")

if __name__ == "__main__":
    wsi_path = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.svs"
    valid_dir = "/Users/franz/Documents/Code/MSI/Franz_MSI/test_tiles/valid"
    invalid_dir = "/Users/franz/Documents/Code/MSI/Franz_MSI/test_tiles/invalid"
    export_tile_samples(wsi_path, valid_dir, invalid_dir, max_samples=16)
