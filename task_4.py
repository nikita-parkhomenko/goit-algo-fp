import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(
        tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors
    )
    plt.title("Візуалізація бінарної купи")
    plt.show()


def heap_to_tree(heap, index=0):
    """
    Рекурсивно будує дерево вузлів із масиву-купи.
    Лівий нащадок вузла i: 2*i + 1
    Правий нащадок вузла i: 2*i + 2
    """
    if index >= len(heap):
        return None

    node = Node(heap[index])

    node.left = heap_to_tree(heap, 2 * index + 1)
    node.right = heap_to_tree(heap, 2 * index + 2)

    return node


def visualize_heap(heap):
    """Приймає список-купу та відображає її як дерево."""
    if not heap:
        print("Купа порожня.")
        return
    root = heap_to_tree(heap)
    draw_tree(root)


import heapq

data = [10, 4, 5, 30, 15, 8, 2]
heapq.heapify(data)

print("Купа (масив):", data)
visualize_heap(data)
