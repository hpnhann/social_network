import json

notebook_path = r"c:\Users\Admin\Downloads\robustness_network\SocialNetwork_1_0.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# The installation cell
install_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {"id": "install_libs_cell"},
    "outputs": [],
    "source": [
        "# Install necessary libraries\n",
        "!pip install folium matplotlib seaborn networkx pandas numpy\n"
    ]
}

# Check if the first cell already has pip install
if nb['cells'][0]['source'][0].startswith("!pip install"):
    print("Installation cell already exists. Updating it...")
    nb['cells'][0] = install_cell
else:
    print("Inserting installation cell at the top...")
    nb['cells'].insert(0, install_cell)

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2, ensure_ascii=False)

print("Notebook updated with installation instructions.")
