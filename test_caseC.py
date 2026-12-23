print("TEST CASE 3: Output File Verification")

K = 20

# Check Jaccard output file
with open("Jaccard.txt", "r") as file:
    jaccard_lines = file.readlines()

# Check Katz output file
with open("Katz.txt", "r") as file:
    katz_lines = file.readlines()

print("Jaccard predictions:", len(jaccard_lines))
print("Katz predictions:", len(katz_lines))

assert len(jaccard_lines) == K
assert len(katz_lines) == K

print("Test Case 3 Passed!")