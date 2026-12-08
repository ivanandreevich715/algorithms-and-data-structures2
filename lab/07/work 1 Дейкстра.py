
n, s, f = map(int, input().split())

s -= 1
f -= 1

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)


INF = float('inf')

dist = [INF] * n
visited = [False] * n

dist[s] = 0


for _ in range(n):

    min_dist = INF
    min_index = -1

    for i in range(n):
        if not visited[i] and dist[i] < min_dist:
            min_dist = dist[i]
            min_index = i

    if min_index == -1:
        break

    visited[min_index] = True

    for i in range(n):
        if graph[min_index][i] != -1 and not visited[i]:
            new_dist = dist[min_index] + graph[min_index][i]

            if new_dist < dist[i]:
                dist[i] = new_dist


if dist[f] == INF:
    print(-1)
else:
    print(dist[f])
