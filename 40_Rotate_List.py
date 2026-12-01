# Problem: Rotate a list to the right by k positions (k can be larger than the length).
# Sample: [1,2,3,4,5], k=2 → [4,5,1,2,3]


x = [1, 2, 3, 4, 5]
k = 2

if not x:
    rotated = []

else:
    k = k % len(x)
    rotated = x[-k :] + x[: -k]

print(rotated)
