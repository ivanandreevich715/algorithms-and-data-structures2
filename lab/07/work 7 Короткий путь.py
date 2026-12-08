
n = int(input())

dist = []

for i in range(n):
    row = list(map(int, input().split()))
    dist.append(row)


for k in range(n):
    for i in range(n):
        for j in range(n):

            new_dist = dist[i][k] + dist[k][j]

            if new_dist < dist[i][j]:
                dist[i][j] = new_dist


negative_cycle = False

for i in range(n):
    if dist[i][i] < 0:
        negative_cycle = True
        break


if negative_cycle:
    print(-1)

else:
    answer = float('inf')

    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < answer:
                answer = dist[i][j]

    print(answer)
