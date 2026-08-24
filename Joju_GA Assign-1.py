# Compare Adjacency Matrix and Adjacency List

# Accept number of vertices
n = int(input("Enter number of vertices: "))

# Accept vertex names
vertices = []
for i in range(n):
    vertex = input(f"Enter vertex {i + 1}: ")
    vertices.append(vertex)

# Initialize adjacency matrix
matrix = [[0 for _ in range(n)] for _ in range(n)]

# Initialize adjacency list
adj_list = {vertex: [] for vertex in vertices}

# Accept number of edges
e = int(input("Enter number of edges: "))

# Accept edges
for i in range(e):
    print(f"\nEnter edge {i + 1}:")
    v1 = input("Enter first vertex: ")
    v2 = input("Enter second vertex: ")

    # Find index of vertices
    i1 = vertices.index(v1)
    i2 = vertices.index(v2)

    # For an undirected graph
    matrix[i1][i2] = 1
    matrix[i2][i1] = 1

    adj_list[v1].append(v2)
    adj_list[v2].append(v1)


# Display adjacency matrix
print("\n--- Adjacency Matrix ---")

print("    ", end="")
for vertex in vertices:
    print(vertex, end=" ")
print()

for i in range(n):
    print(vertices[i], end="   ")
    for j in range(n):
        print(matrix[i][j], end=" ")
    print()


# Display adjacency list
print("\n--- Adjacency List ---")

for vertex in vertices:
    print(vertex, "->", adj_list[vertex])


# Calculate storage requirements
matrix_storage = n * n
list_storage = n + (2 * e)

print("\n--- Storage Requirement ---")
print("Adjacency Matrix entries:", matrix_storage)
print("Adjacency List entries:", list_storage)


# Compare
if list_storage < matrix_storage:
    print("\nAdjacency List requires less storage.")
elif matrix_storage < list_storage:
    print("\nAdjacency Matrix requires less storage.")
else:
    print("\nBoth require the same storage.")


# Sparse graph
print("\nFor a sparse graph, Adjacency List is more suitable.")