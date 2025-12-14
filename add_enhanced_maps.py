import json

# The enhanced visualization code
new_code = r"""#!/usr/bin/env python
# coding: utf-8
# LÊ HOÀNG QUÂN (22521179) - ENHANCED MAP VISUALIZATIONS
# Additional visualizations for Final Report

print("=" * 80)
print("ENHANCED MAP VISUALIZATIONS FOR FINAL REPORT")
print("=" * 80)

import folium
from folium.plugins import HeatMap, AntPath
import networkx as nx
import numpy as np

# ============================================
# 4. ENHANCED MAP FUNCTIONS
# ============================================

def visualize_global_flow(graph, limit_edges=1000, title="Global_Flow_Map"):
    \"\"\"
    Visualize global network flow with directed animations
    \"\"\"
    print(f"\nGeneratng {title}...")
    m = folium.Map(location=[20, 0], zoom_start=2, tiles='CartoDB dark_matter')
    
    # 1. Plot Nodes (Airports) - Scaled by Degree
    degrees = dict(graph.degree())
    max_degree = max(degrees.values()) if degrees else 1
    
    nodes_plotted = 0
    for node in graph.nodes():
        if 'Latitude' in graph.nodes[node] and 'Longitude' in graph.nodes[node]:
            deg = degrees.get(node, 0)
            # Only plot significant nodes to save performance
            if deg > max_degree * 0.05: 
                folium.CircleMarker(
                    location=(graph.nodes[node]['Latitude'], graph.nodes[node]['Longitude']),
                    radius=2 + (deg / max_degree) * 5,
                    color='#3388ff',
                    fill=True,
                    fill_opacity=0.6,
                    popup=f"{graph.nodes[node].get('Name')} (Deg: {deg})"
                ).add_to(m)
                nodes_plotted += 1

    # 2. Plot Directed Edges (Flow)
    # Filter for most important edges (e.g., international or high centrality)
    edges_to_plot = []
    
    # Simple heuristic: Prioritize edges between high-degree nodes
    all_edges = sorted(graph.edges(), 
                      key=lambda e: degrees.get(e[0],0) + degrees.get(e[1],0), 
                      reverse=True)
    
    count = 0
    for u, v in all_edges:
        if count >= limit_edges:
            break
            
        if 'Latitude' in graph.nodes[u] and 'Latitude' in graph.nodes[v]:
            coords = [
                (graph.nodes[u]['Latitude'], graph.nodes[u]['Longitude']),
                (graph.nodes[v]['Latitude'], graph.nodes[v]['Longitude'])
            ]
            edges_to_plot.append(coords)
            count += 1
            
    # Add AntPath for directed flow effect
    if edges_to_plot:
        AntPath(
            locations=edges_to_plot,
            color='#ff3355',       # Red-ish color
            weight=1.5,
            opacity=0.4,           # Transparency as requested
            pulse_color='#ffffff', # White pulse
            delay=1500,
            hardware_acceleration=True
        ).add_to(m)

    output_file = f"{title}.html"
    m.save(output_file)
    print(f"  Saved {output_file} (Nodes: {nodes_plotted}, Edges: {count})")
    return m

def visualize_airport_heatmap(graph, title="Airport_Density_Heatmap"):
    \"\"\"
    Visualize airport density as a Heatmap
    \"\"\"
    print(f"\nGenerating {title}...")
    m = folium.Map(location=[20, 0], zoom_start=2, tiles='CartoDB dark_matter')
    
    heat_data = []
    degrees = dict(graph.degree())
    
    for node in graph.nodes():
        if 'Latitude' in graph.nodes[node] and 'Longitude' in graph.nodes[node]:
            # Weight by degree (importance)
            weight = degrees.get(node, 1)
            heat_data.append([
                graph.nodes[node]['Latitude'], 
                graph.nodes[node]['Longitude'],
                weight
            ])
            
    HeatMap(heat_data, radius=15, blur=10, max_zoom=10).add_to(m)
    
    output_file = f"{title}.html"
    m.save(output_file)
    print(f"  Saved {output_file}")
    return m

def visualize_top_hubs(graph, top_n=5):
    \"\"\"
    Visualize connections from Top Hubs specifically
    \"\"\"
    print(f"\nGenerating Top {top_n} Hubs Map...")
    m = folium.Map(location=[20, 0], zoom_start=2, tiles='CartoDB positron')
    
    degrees = dict(graph.degree())
    top_nodes = sorted(degrees, key=degrees.get, reverse=True)[:top_n]
    
    colors = ['red', 'blue', 'green', 'purple', 'orange']
    
    for i, hub in enumerate(top_nodes):
        hub_color = colors[i % len(colors)]
        hub_coords = (graph.nodes[hub]['Latitude'], graph.nodes[hub]['Longitude'])
        
        # Plot Hub
        folium.Marker(
            location=hub_coords,
            popup=f"HUB: {graph.nodes[hub]['Name']}",
            icon=folium.Icon(color=hub_color, icon='star')
        ).add_to(m)
        
        # Plot connections
        hub_edges = []
        for neighbor in graph.successors(hub):
             if 'Latitude' in graph.nodes[neighbor]:
                 neigh_coords = (graph.nodes[neighbor]['Latitude'], graph.nodes[neighbor]['Longitude'])
                 hub_edges.append([hub_coords, neigh_coords])
        
        # Static lines for hub connections
        folium.PolyLine(
            hub_edges,
            color=hub_color,
            weight=1,
            opacity=0.3
        ).add_to(m)

    m.save(f"Top_{top_n}_Hubs.html")
    print(f"  Saved Top_{top_n}_Hubs.html")
    return m

# ============================================
# 5. EXECUTION
# ============================================

def run_enhanced_maps():
    global G
    if 'G' not in globals():
        print("Graph G not found in memory.")
        return

    # 1. Global Flow Map (Directed + Transparency)
    visualize_global_flow(G, limit_edges=1500, title="Global_Airline_Flows")
    
    # 2. Heatmap
    visualize_airport_heatmap(G)
    
    # 3. Top Hubs
    visualize_top_hubs(G, top_n=5)
    
    print("\nEnhanced visualization generation complete.")

if __name__ == "__main__":
    run_enhanced_maps()
"""

notebook_path = r"c:\Users\Admin\Downloads\robustness_network\SocialNetwork_1_0.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Create the new cell
new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {"id": "enhanced_maps_cell"},
    "outputs": [],
    "source": new_code.splitlines(keepends=True)
}

# Append to the end
print("Appending Enhanced Maps cell to the end...")
nb['cells'].append(new_cell)

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2, ensure_ascii=False)

print("Notebook updated successfully with enhanced maps.")
