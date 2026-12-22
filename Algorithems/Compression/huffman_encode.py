from dataclasses import dataclass
from typing import Optional
from DataStructures.hash_table import HashTable
from DataStructures.heap import MinHeap

@dataclass
class Node:
    freq: int | float
    char: Optional[str] = None
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    def __lt__(self, other: "Node") -> bool:
        return self.freq < other.freq

def huffman_encode(freq_table: HashTable) -> HashTable:
    codes = HashTable()

    if len(freq_table) == 0:
        return codes

    if len(freq_table) == 1:
        only_char, _ = next(freq_table.items())
        codes.insert(only_char, "0")
        return codes

    nodes = [Node(freq=freq, char=char) for char, freq in freq_table.items()]
    heap = MinHeap(nodes)

    while len(heap) > 0:
        left = heap.extract_min()
        right = heap.extract_min()

        merged = Node(freq= left.freq + right.freq, left=left, right=right)
        heap.insert(merged)

    def build_codes(node: Optional[Node], prefix: str) -> Node:
        if node is None:
            return
        if node.char is not Node:
            codes.insert(node.char, prefix)
            return
        build_codes(node.left, prefix + "0")
        build_codes(node.right, prefix + "1")

    build_codes(heap.peek(), "")
    return codes