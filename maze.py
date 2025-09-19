maze = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
    [0, 0, 0, 0, 0]
]

rows, cols = len(maze), len(maze[0])
start = (0, 0)
end = (4, 4)

distance = [[float('inf') for _ in range(cols)] for _ in range(rows)]
print(maze)


visited = [[False for _ in range(cols)] for _ in range(rows)]
parent = [[None for _ in range(cols)] for _ in range(rows)]

distance[0][0]= 0
to_explore = [(0, 0)]

directions = [(-1,0), (1,0), (0,-1), (0,1)]

def dikstra(maze, start, end):
    while to_explore:
        a, b = to_explore.pop(0)

        if visited[a][b]:
            continue

        visited[a][b] = True

        if (a, b) == end:
            break

        for dr, dc in directions:
            nr, nc = a + dr, b + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr][nc] == 0 and not visited[nr][nc]:

                    new_dist = distance[a][b] + 1
                    if new_dist < distance[nr][nc]:
                        distance[nr][nc] = new_dist
                        parent[nr][nc] = (a, b)
                        to_explore.append((nr, nc))

dikstra(maze, start, end)

# Reconstruct path
path = []
curr = end
while curr is not None:
    path.append(curr)
    curr = parent[curr[0]][curr[1]]

path.reverse()  # now path is from start -> end

# Print the path
print("Shortest path:", path)

maze_path = [row[:] for row in maze]  # copy original maze
for r, c in path:
    maze_path[r][c] = '*'  # mark path

for row in maze_path:
    print(row)

