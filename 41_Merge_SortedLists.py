# Problem: Merge two already sorted lists into one sorted list without using sort().
# Sample: [1,4,7] and [2,3,9,10] → [1,2,3,4,7,9,10]

x = [1, 4, 7]
y = [2, 3, 9, 10]

# allocate result list for combined length
z = [0] * (len(x) + len(y))

i = 0  # pointer for x
j = 0  # pointer for y
k = 0  # write position in z

# pick smaller current element until one list ends
while i < len(x) and j < len(y):
    if x[i] < y[j]:
        z[k] = x[i]
        i += 1
    else:
        z[k] = y[j]
        j += 1
    k += 1

# copy leftover items from whichever list has elements left
if i < len(x):
    z[k:] = x[i:]
else:
    z[k:] = y[j:]

print(z)