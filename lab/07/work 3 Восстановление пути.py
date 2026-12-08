
import heapq

n, s, f = map(int, input().split())

s -= 1
f -= 1

edges = [dict() for _ in range(n)]

for i in range(n):
    row = list(map(int, input().split()))

    for j in range(n):
        if row[j] != -1:
            edges[i][j] = row[j]


dist = [float('inf')] * n
dist[s] = 0

parent = [-1] * n

heap = [[0, s]]
processed = [False] * n

while len(heap) != 0:
    current_dist, current_node = heapq.heappop(heap)

    if processed[current_node]:
        continue

    processed[current_node] = True

    for neighbour, weight in edges[current_node].items():

        if not processed[neighbour]:
            new_distance = current_dist + weight

            if new_distance < dist[neighbour]:
                dist[neighbour] = new_distance
                parent[neighbour] = current_node

                heapq.heappush(heap, [new_distance, neighbour])


if dist[f] == float('inf'):
    print(-1)

else:
    path = []
    current = f

    while current != s:
        path.append(current + 1)
        current = parent[current]

    path.append(s + 1)
    path.reverse()

    print(*path)
