
n, m = map(int, input().split())

INF = float('inf')

dist = [[INF] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0


for i in range(m):
    s, e, l = map(int, input().split())

    s -= 1
    e -= 1

    dist[s][e] = l
    dist[e][s] = l


for k in range(n):
    for i in range(n):
        for j in range(n):

            new_dist = dist[i][k] + dist[k][j]

            if new_dist < dist[i][j]:
                dist[i][j] = new_dist


best_city = 0
best_max = INF

for i in range(n):
    max_dist = max(dist[i])

    if max_dist < best_max:
        best_max = max_dist
        best_city = i


print(best_city + 1)
