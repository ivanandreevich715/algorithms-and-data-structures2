
import sys
import heapq
from array import array

input = sys.stdin.buffer.readline

num = int(input())

INF = 2009000999

for _ in range(num):
    n, m = map(int, input().split())

    head = array('i', [-1]) * n
    to = array('i')
    weight = array('i')
    next_edge = array('i')

    for i in range(m):
        u, v, w = map(int, input().split())

        to.append(v)
        weight.append(w)
        next_edge.append(head[u])
        head[u] = len(to) - 1

        to.append(u)
        weight.append(w)
        next_edge.append(head[v])
        head[v] = len(to) - 1

    s = int(input())

    dist = [INF] * n
    dist[s] = 0

    heap = [s]

    while heap:
        key = heapq.heappop(heap)

        current_dist, v = divmod(key, n)

        if current_dist != dist[v]:
            continue

        e = head[v]

        while e != -1:
            u = to[e]
            w = weight[e]

            new_dist = current_dist + w

            if new_dist < dist[u]:
                dist[u] = new_dist
                heapq.heappush(heap, new_dist * n + u)

            e = next_edge[e]

    print(*dist)


