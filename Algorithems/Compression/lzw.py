from unittest import result

from DataStructures.hash_table import HashTable


def lzw_compress(text: str) -> list[int]:
    dictionary = HashTable(512)
    for i in range(256):
        dictionary.insert(chr(i), i)

    next_code = 256
    w = ""
    compressed: list[int] = []

    for c in text:
        wc = w + c
        if wc in dictionary:
            w = wc
        else:
            compressed.append(dictionary.get(w))
            dictionary.insert(wc, next_code)
            next_code  += 1
            w = c

    if w:
        compressed.append(dictionary.get(w))

    return compressed

def lzw_decompress(compressed: list[int]) -> str:
    if not compressed:
        return ""

    dictionary = HashTable(512)
    for i in range(256):
        dictionary.insert(i, chr(i))

    next_code = 256
    prev = dictionary.get(compressed[0])
    result = [prev]

    for code in compressed[1:]:
        if code in dictionary:
            entry = dictionary.get(code)
        elif code == next_code:
            entry = prev + prev[0]
        else:
            raise ValueError(f"Invalid LZW code: {code}")

        result.append(entry)
        dictionary.insert(next_code, prev + entry[0])
        next_code += 1
        prev = entry

    return "".join(result)