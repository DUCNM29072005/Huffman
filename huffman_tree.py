import heapq

class Node:
    def __init__(self, content, weight):
        self.content = content
        self.weight = weight
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.weight < other.weight

def build_huffman_tree(freq_table):
    heap = []
    for content, weight in freq_table.items():
        heapq.heappush(heap, Node(content, weight))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        parent = Node(None, left.weight + right.weight)
        parent.left = left
        parent.right = right
        heapq.heappush(heap, parent)

    return heap[0]

def build_codes(root):
    codes = {}
    def generate_code(node, current_code):
        if node is None:
            return
        if node.content is not None:
            codes[node.content] = current_code
            return
        generate_code(node.left, current_code + '0')
        generate_code(node.right, current_code + '1')
    generate_code(root, '')
    return codes
