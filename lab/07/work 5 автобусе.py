
import heapq

N = int(input())

d, v = map(int, input().split())

R = int(input())

edges = [[] for _ in range(N)]

for i in range(R):
    a, departure, b, arrival = map(int, input().split())

    a -= 1
    b -= 1

    edges[a].append((departure, b, arrival))


dist = [float('inf')] * N
dist[d - 1] = 0

heap = [[0, d - 1]]
processed = [False] * N

while len(heap) != 0:
    current_time, current_node = heapq.heappop(heap)

    if processed[current_node]:
        continue

    processed[current_node] = True

    for departure, neighbour, arrival in edges[current_node]:

        if departure >= current_time and not processed[neighbour]:

            if arrival < dist[neighbour]:
                dist[neighbour] = arrival
                heapq.heappush(heap, [arrival, neighbour])


if dist[v - 1] == float('inf'):
    print(-1)
else:
    print(dist[v - 1])
