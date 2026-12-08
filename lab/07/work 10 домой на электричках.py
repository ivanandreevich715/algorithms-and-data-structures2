
import heapq
import sys

data = list(map(int, sys.stdin.buffer.read().split()))

index = 0

N = data[index]
E = data[index + 1]
index += 2

M = data[index]
index += 1

edges = [[] for _ in range(N)]

for i in range(M):
    K = data[index]
    index += 1

    stops = []

    for j in range(K):
        station = data[index] - 1
        time = data[index + 1]
        index += 2

        stops.append((station, time))

    for j in range(K - 1):
        from_station, departure = stops[j]
        to_station, arrival = stops[j + 1]

        edges[from_station].append((departure, to_station, arrival))


INF = float('inf')

dist = [INF] * N
dist[0] = 0

heap = [[0, 0]]
processed = [False] * N

while len(heap) != 0:
    current_time, current_station = heapq.heappop(heap)

    if processed[current_station]:
        continue

    processed[current_station] = True

    for departure, neighbour, arrival in edges[current_station]:

        if departure >= current_time and not processed[neighbour]:

            if arrival < dist[neighbour]:
                dist[neighbour] = arrival
                heapq.heappush(heap, [arrival, neighbour])


if dist[E - 1] == INF:
    print(-1)
else:
    print(dist[E - 1])

