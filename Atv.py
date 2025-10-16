import matplotlib.pyplot as plt
import networkx as nx

def plot_binary_tree(tree_structure):
    G = nx.DiGraph()
    for node, children in tree_structure.items():
        for child in children:
            if child is not None:
                G.add_edge(node, child)
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue", font_size=10, font_weight="bold", arrows=True)
    plt.title("Árvore Binária")
    plt.show()

def pre_order(tree, node):
    if node is None:
        return []
    return [node] + pre_order(tree, tree.get(node, [None])[0]) + pre_order(tree, tree.get(node, [None])[1])

def in_order(tree, node):
    if node is None:
        return []
    return in_order(tree, tree.get(node, [None])[0]) + [node] + in_order(tree, tree.get(node, [None])[1])

def post_order(tree, node):
    if node is None:
        return []
    return post_order(tree, tree.get(node, [None])[0]) + post_order(tree, tree.get(node, [None])[1]) + [node]

def remove_node_and_replot(tree_structure, node_to_remove):
    tree_structure = {key: [child for child in children if child != node_to_remove] for key, children in tree_structure.items()}
    tree_structure = {key: children for key, children in tree_structure.items() if key != node_to_remove}
    plot_binary_tree(tree_structure)
    return tree_structure

sequence = [60, 50, 70, 40, 65, 55, 75]
tree_structure = {60: [50, 70], 50: [40, None], 70: [65, 75], 40: [None, None], 65: [None, None], 75: [None, None]}
plot_binary_tree(tree_structure)

pre_order_sequence = pre_order(tree_structure, 60)
in_order_sequence = in_order(tree_structure, 60)
post_order_sequence = post_order(tree_structure, 60)

tree_structure_after_removal_50 = remove_node_and_replot(tree_structure, 50)
tree_structure_after_removal_60 = remove_node_and_replot(tree_structure_after_removal_50, 60)
