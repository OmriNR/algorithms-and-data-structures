from DataStructures.hash_table import HashTable

def is_sub_array(a1, a2) -> bool:
    m = len(a1)
    n = len(a2)

    if n > m:
        return False

    table = HashTable()
    for i in range(m):
        table.insert(a1[i], i)

    for i in range(n):
        if table.get(a2[i]) == None:
            return False

    return True