def naive_search(text: str, pattern : str):
    if text == pattern:
        return True

    if len(text) < len(pattern):
        return False

    for i in range(len(text) - len(pattern) + 1):
        if text[i:i+len(pattern)] == pattern:
            return True

    return False