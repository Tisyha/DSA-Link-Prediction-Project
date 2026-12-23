from link_prediction import graph, candidate_pairs
print("TEST CASE 1: Graph Creation")

print("Total students:", len(graph))
print("Total existing edges:", sum(len(v) for v in graph.values()) // 2)
print("Total candidate pairs:", len(candidate_pairs))

assert len(graph) == 327
assert sum(len(v) for v in graph.values()) // 2 == 5818
assert len(candidate_pairs) == 47483

print("Test Case 1 Passed!")