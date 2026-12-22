def max_box_stack_single_copy(boxes):
    k = len(boxes)

    orientations = []
    for box_id, (d1, d2, d3) in enumerate(boxes):
        for w, l , h in [(d1, d2, d3), (d1, d2, d3), (d1, d2, d3)]:
            orientations.append((min(w, l), max(w, l), h, box_id))

    orientations.sort(key=lambda b: b[0] * b[1], reverse=True)
    n =len(orientations)

    dp = [[0] * n for _ in range(1 << k)]
    parent = [[None] * n for _ in range(1 << k)]

    for i, (w, l, h, box_id) in enumerate(orientations):
        dp[1 << box_id][i] = h

    for mask in range(1, 1 << k):
        for j in range(n):
            if dp[mask][j] == 0:
                continue
            w_j, l_j, _, _ = orientations[j]

            for i in range(j + 1, n):
                w_i, l_i, h_i, id_i = orientations[i]

                if w_i < w_j and l_i < l_j and (mask & (1 << id_i)) == 0:
                    new_mask = mask | (1 << id_i)
                    new_height = dp[mask][j] + h_i

                    if new_height > dp[new_mask][i]:
                        dp[new_mask][i] = new_height
                        parent[new_mask][i] = (mask, j)

    best_height = 0
    best_state = None
    for mask in range(1, 1 << k):
        for i in range(n):
            if dp[mask][i] > best_height:
                best_height = dp[mask][i]
                best_state = (mask, i)

    tower = []
    curr = best_state
    while curr is not None:
        mask, i = curr
        tower.append(orientations[i])
        curr = parent[mask][i]
    tower.reverse()

    return best_height, tower