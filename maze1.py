import heapq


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
distance[start[0]][start[1]] = 0
parent = [[None for _ in range(cols)] for _ in range(rows)]


directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def heuristic(cell, goal):
    r, c = cell
    gr, gc = goal
    return abs(r - gr) + abs(c - gc)


def A_star(maze, start, end):
    heap = []
    g_start = 0
    f_start = g_start + heuristic(start, end)
    heapq.heappush(heap, (f_start, g_start, start))

    while heap:
        f_curr, g_curr, (r, c) = heapq.heappop(heap)


        if (r, c) == end:
            break


        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
                g_new = g_curr + 1
                if g_new < distance[nr][nc]:
                    distance[nr][nc] = g_new
                    parent[nr][nc] = (r, c)
                    f_new = g_new + heuristic((nr, nc), end)
                    heapq.heappush(heap, (f_new, g_new, (nr, nc)))


A_star(maze, start, end)


path = []
curr = end
if parent[end[0]][end[1]] is None and end != start:
    print("No path found!")
else:
    while curr is not None:
        path.append(curr)
        curr = parent[curr[0]][curr[1]]
    path.reverse()

    print("Shortest path:", path)

    # Mark path on maze
    maze_path = [row[:] for row in maze]
    for r, c in path:
        maze_path[r][c] = '*'

    for row in maze_path:
        print(row)
