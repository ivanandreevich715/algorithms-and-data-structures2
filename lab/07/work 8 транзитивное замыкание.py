
n = int(input())

reach = []

for i in range(n):
    row = list(map(int, input().split()))
    reach.append(row)


for k in range(n):
    for i in range(n):
        for j in range(n):

            if reach[i][k] == 1 and reach[k][j] == 1:
                reach[i][j] = 1


for row in reach:
    print(*row)
