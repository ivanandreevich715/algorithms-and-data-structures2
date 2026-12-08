n, s, t = map(int, input().split())

s -= 1
t -= 1

INF = 10**18

dist = []

for i in range(n):
    row = list(map(int, input().split()))

    for j in range(n):
        if row[j] == -1:
            row[j] = INF

    dist.append(row)


for k in range(n):
    for i in range(n):
        for j in range(n):

            if dist[i][k] != INF and dist[k][j] != INF:

                new_dist = dist[i][k] + dist[k][j]

                if new_dist < dist[i][j]:
                    dist[i][j] = new_dist


if dist[s][t] == INF:
    print(-1)
else:
    print(dist[s][t])
