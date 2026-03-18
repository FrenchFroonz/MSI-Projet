import json
import sys

def explore_geojson(filepath):
    print(f"Loading {filepath}...")
    with open(filepath, 'r') as f:
        data = json.load(f)
        
    print(f"Type: {data.get('type')}")
    features = data.get('features', [])
    print(f"Total features: {len(features)}")
    
    if not features:
        return
        
    properties_keys = set()
    for f in features:
        props = f.get('properties', {})
        if props:
            properties_keys.update(props.keys())
            
    print(f"Available properties across features: {list(properties_keys)}")
    
    print("\nSample feature properties:")
    for i in range(min(5, len(features))):
        print(f"Feature {i}: {features[i].get('properties', {})}")

if __name__ == "__main__":
    filepath = "/Volumes/T7 - APFS/Loménie_Download/One_By_One/IA NICE ADK_ 216 G_M_10_131031.geojson"
    explore_geojson(filepath)
