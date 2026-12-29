def bad_character_shift(pattern: str, mismatch_idx: int, bad_char: str) -> int:
    for i in range(mismatch_idx -1, -1, -1):
        if pattern[i] == bad_char:
            return mismatch_idx - i

    return mismatch_idx + 1

def good_suffix_shift(pattern: str, mismatch_idx: int) -> int:
    m = len(pattern)
    suffix = pattern[mismatch_idx + 1:]
    suffix_len = len(suffix)

    if suffix_len == 0:
        return 1

    for i in range(mismatch_idx, -1, -1):
        if pattern[i: i + suffix_len] == suffix:
            if i == 0 or pattern[i - 1] != pattern[mismatch_idx]:
                return (mismatch_idx + 1) - i

    for length in range(suffix_len - 1, 0, -1):
        if pattern[:length] == suffix[-length:]:
            return m - length

    return m

def boyer_moore(text: str, pattern: str) -> list[int]:
    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return []

    matches = []
    s = 0

    while s <= n -m:
        j = m - 1

        while j>= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            matches.append(s)
            s += good_suffix_shift(pattern, -1)
        else:
            bc_shift = bad_character_shift(pattern, j, text[s + j])
            gs_shift = good_suffix_shift(pattern, j)
            s += max(bc_shift, gs_shift)

    return matches