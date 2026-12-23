print("TEST CASE 2: Jaccard Calculation")

# Create a small sample graph
graph = {
    1: {2, 3, 4},
    2: {1, 3, 5}
}

# Calculate Jaccard coefficient
def jaccard_score(u, v):
    common = graph[u] & graph[v]
    union = graph[u] | graph[v]

    if len(union) == 0:
        return 0

    return len(common) / len(union)

score = jaccard_score(1, 2)

print("Jaccard score:", score)

assert abs(score - 0.2) < 0.000001

print("Test Case 2 Passed!")