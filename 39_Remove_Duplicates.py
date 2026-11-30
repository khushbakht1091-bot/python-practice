# Problem: Remove duplicates from a list while keeping the first occurrence order.
# Sample: [3, 1, 3, 2, 1] → [3, 1, 2]

input_ls = [8, 1, 2, 2, 1]

seen = set()
result = []

for i in input_ls:
    if i not in seen:
        seen.add(i)
        result.append(i)


print(result)
