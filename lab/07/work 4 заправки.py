
import heapq

N = int(input())

prices = list(map(int, input().split()))

M = int(input())

edges = [dict() for _ in range(N)]

for i in range(M):
    u, v = map(int, input().split())

    u -= 1
    v -= 1

    edges[u][v] = prices[u]
    edges[v][u] = prices[v]


dist = [float('inf')] * N
dist[0] = 0

heap = [[0, 0]]
processed = [False] * N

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
                heapq.heappush(heap, [new_distance, neighbour])


if dist[N - 1] == float('inf'):
    print(-1)
else:
    print(dist[N - 1])
