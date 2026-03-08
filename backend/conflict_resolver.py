def detect_conflicts(rules):

    conflicts = []

    for i in range(len(rules)):
        for j in range(i + 1, len(rules)):

            r1 = rules[i]
            r2 = rules[j]

            if r1[1] == r2[1] and r1[2] != r2[2]:
                conflicts.append((r1, r2))

    return conflicts