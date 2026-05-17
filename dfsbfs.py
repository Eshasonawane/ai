from collections import deque


def dfs(g, s, v):
    print(s, end=" ")
    v.add(s)

    for i in g[s]:
        if i not in v:
            dfs(g, i, v)



def bfs(g, s):
    v = set()
    q = deque()

    v.add(s)
    q.append(s)

    while q:
        x = q.popleft()
        print(x, end=" ")

        for i in g[x]:
            if i not in v:
                v.add(i)
                q.append(i)



g = {}

n = int(input("Enter number of vertices: "))

print("Enter vertices:")
for i in range(n):
    a = input()
    g[a] = []

e = int(input("Enter number of edges: "))

print("Enter edges (u v):")
for i in range(e):
    u, v = input().split()
    g[u].append(v)
    g[v].append(u)  

s = input("Enter starting vertex: ")

print("\nDFS:")
visited = set()
dfs(g, s, visited)

print("\n\nBFS:")
bfs(g, s)