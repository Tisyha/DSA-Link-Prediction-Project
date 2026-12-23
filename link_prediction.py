# Create an empty graph
graph = {}

# Open the dataset
with open("contact-high-school-proj-graph.txt", "r") as file:

    # Read every line
    for line in file:

        # Separate the three values
        u, v, weight = map(int, line.split())

        # Add student v to student u's neighbours
        if u not in graph:
            graph[u] = set()

        graph[u].add(v)

        # Add student u to student v's neighbours
        if v not in graph:
            graph[v] = set()

        graph[v].add(u)

print("Graph created successfully!")
print("Total students:", len(graph))

# Calculate Jaccard Coefficient
def jaccard_score(u, v):

    # Find common neighbours
    common = graph[u] & graph[v]

    # Find all unique neighbours
    union = graph[u] | graph[v]

    # Calculate Jaccard score
    if len(union) == 0:
        return 0

    return len(common) / len(union)

# Test the Jaccard function
score = jaccard_score(1, 2)

print("Jaccard score:", score)

# Find all pairs of students who are not connected
nodes = sorted(graph.keys())

candidate_pairs = []

for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):

        u = nodes[i]
        v = nodes[j]

        # Check whether the connection does not exist
        if v not in graph[u]:
            candidate_pairs.append((u, v))

print("Total candidate pairs:", len(candidate_pairs))

# Calculate Jaccard scores for all candidate pairs
K = int(input("\nEnter the value of K: "))
while K <= 0:
    print("Please enter a positive number.")
    K = int(input("Enter the value of K: "))
jaccard_results = []

for u, v in candidate_pairs:
    score = jaccard_score(u, v)

    jaccard_results.append((score, u, v))

# Sort by score in descending order
jaccard_results.sort(reverse=True)
jaccard_results = jaccard_results[:K]

print("Jaccard scores calculated successfully!")
print("Total Jaccard results:", len(jaccard_results))
# Display the top 10 Jaccard predictions
print(f"\nTop {K} Jaccard Predictions:")

for score, u, v in jaccard_results:
    print(u, v, score)

    # Save Jaccard results into a text file
with open("Jaccard.txt", "w") as file:

    for score, u, v in jaccard_results:
        file.write(f"{u} {v} {score}\n")

print("\nJaccard results saved successfully!")

# Calculate Katz scores for all missing connections
def calculate_katz():

    beta = 0.1
    katz_results = []

    # Check each student as a starting point
    for u in nodes:

        # Initially, there is one way to reach u itself
        current = {u: 1}

        scores = {}

        # Calculate paths of lengths 1 to 6
        for length in range(1, 7):

            next_counts = {}

            # Explore neighbours of the current nodes
            for student, count in current.items():

                for neighbour in graph[student]:

                    next_counts[neighbour] = (
                        next_counts.get(neighbour, 0) + count
                    )

            current = next_counts

            # Start adding scores from path length 2
            if length >= 2:

                for v, count in current.items():

                    if v > u and v not in graph[u]:

                        scores[v] = (
                            scores.get(v, 0)
                            + (beta ** length) * count
                        )

        # Store the scores
        for v, score in scores.items():
            katz_results.append((score, u, v))

    # Sort scores from highest to lowest
    katz_results.sort(reverse=True)
    katz_results = katz_results[:K]

    return katz_results

# Get the number of top predictions required

# Calculate Katz scores
katz_results = calculate_katz()

print("\nKatz calculation completed!")
print("Total Katz results:", len(katz_results))

# Display top 10 Katz predictions
print(f"\nTop {K} Katz Predictions:")

for score, u, v in katz_results:
    print(u, v, score)

    # Save Katz results into a text file
with open("Katz.txt", "w") as file:

    for score, u, v in katz_results:
        file.write(f"{u} {v} {score}\n")

print("\nKatz results saved successfully!")