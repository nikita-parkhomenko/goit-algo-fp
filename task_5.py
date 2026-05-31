import uuid
import heapq
import networkx as nx
from collections import deque
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def heap_to_tree(heap, index=0):
    if index >= len(heap):
        return None
    node = Node(heap[index])
    node.left = heap_to_tree(heap, 2 * index + 1)
    node.right = heap_to_tree(heap, 2 * index + 2)
    return node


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


def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(
        tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors
    )
    plt.title(title)
    plt.show()


def get_color(step, total):
    """
    Генерує колір від темно-синього до світло-блакитного
    залежно від кроку обходу (чим пізніше — тим світліше).
    """
    ratio = step / max(total - 1, 1)
    r = int(18 + ratio * (173 - 18))  # 18 -> 173
    g = int(150 + ratio * (216 - 150))  # 150 -> 216
    b = int(240 + ratio * (230 - 240))  # 240 -> 230
    return f"#{r:02X}{g:02X}{b:02X}"


def collect_all_nodes(root):
    """Збирає всі вузли дерева у список (для підрахунку загальної кількості)."""
    nodes = []
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            nodes.append(node)
            stack.append(node.left)
            stack.append(node.right)
    return nodes


# DFS обхід у глибину (стек)


def dfs(root):
    all_nodes = collect_all_nodes(root)
    total = len(all_nodes)

    visit_order = []
    stack = [root]

    while stack:
        node = stack.pop()
        if node:
            visit_order.append(node)
            stack.append(node.right)
            stack.append(node.left)

    for step, node in enumerate(visit_order):
        node.color = get_color(step, total)

    return root


# BFS обхід у ширину (черга)


def bfs(root):
    all_nodes = collect_all_nodes(root)
    total = len(all_nodes)

    visit_order = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            visit_order.append(node)
            queue.append(node.left)
            queue.append(node.right)

    for step, node in enumerate(visit_order):
        node.color = get_color(step, total)

    return root


data = [10, 4, 5, 30, 15, 8, 2]
heapq.heapify(data)

# DFS
root_dfs = heap_to_tree(data)
dfs(root_dfs)
draw_tree(root_dfs, "DFS — обхід у глибину (темний = перший, світлий = останній)")

# BFS
root_bfs = heap_to_tree(data)
bfs(root_bfs)
draw_tree(root_bfs, "BFS — обхід у ширину (темний = перший, світлий = останній)")
