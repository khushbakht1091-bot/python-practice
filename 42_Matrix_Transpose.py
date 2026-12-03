# Problem: Transpose a matrix stored as a list of lists. 
# Sample: [[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]] 

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]

transpose = [list(row) for row in zip(*matrix)]
print(transpose)