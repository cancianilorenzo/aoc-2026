from collections import Counter
import math

with open("input.txt") as f:
    input = [int(line.strip()) for line in f if line.strip()]

counter = Counter(input)
# top_3 = counter.most_common(3) # Most common

# result = math.prod(val for val, count in top_3)


least_3 = counter.most_common()[: -3 - 1 : -1] # Least common

result = math.prod(val for val, count in least_3)

print(result)
