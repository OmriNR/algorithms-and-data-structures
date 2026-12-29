def rabin_karp(text: str, pattern: str, base: int = 256, prime: int = 101) -> list[int]:
    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return []

    matches = []
    pattern_hash = 0
    window_hash = 0

    h = pow(base, m - 1, prime)

    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(text[i])) % prime
        window_hash = (base * window_hash + ord(text[i])) % prime

    for i in range(m):
        if pattern_hash == window_hash:
            if text[i : i + m] == pattern:
                matches.append(i)

        if i < n - m:
            window_hash = (base * (window_hash - ord(text[i]) * h) + ord(text[i + m])) % prime

    return matches