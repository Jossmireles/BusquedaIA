from collections import deque
import heapq

# Laberinto 20x20 (0 = libre, 1 = obstáculo)
laberinto = [
[0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0],
[1,1,0,0,1,0,1,1,1,0,1,0,1,1,0,0,1,0,1,0],
[0,0,0,1,0,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0],
[0,1,1,1,0,1,1,0,1,1,1,1,0,1,0,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0],
[0,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,0],
[0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0],
[0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,1,1,0],
[0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0],
[0,1,1,1,1,1,0,1,1,1,1,1,1,0,1,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],
[0,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

inicio = (0, 0)
meta = (19, 19)

movimientos = [(1,0), (-1,0), (0,1), (0,-1)]

def dentro(x, y):
    return 0 <= x < 20 and 0 <= y < 20

# BFS
def bfs():
    cola = deque([(inicio, [inicio])])
    visitados = set([inicio])

    while cola:
        (x, y), camino = cola.popleft()
        if (x, y) == meta:
            return camino
        for dx, dy in movimientos:
            nx, ny = x + dx, y + dy
            if dentro(nx, ny) and laberinto[nx][ny] == 0 and (nx, ny) not in visitados:
                visitados.add((nx, ny))
                cola.append(((nx, ny), camino + [(nx, ny)]))
    return None

# DFS
def dfs():
    pila = [(inicio, [inicio])]
    visitados = set([inicio])

    while pila:
        (x, y), camino = pila.pop()
        if (x, y) == meta:
            return camino
        for dx, dy in movimientos:
            nx, ny = x + dx, y + dy
            if dentro(nx, ny) and laberinto[nx][ny] == 0 and (nx, ny) not in visitados:
                visitados.add((nx, ny))
                pila.append(((nx, ny), camino + [(nx, ny)]))
    return None

# A*
def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_estrella():
    heap = [(0, inicio, [inicio])]
    visitados = set()

    while heap:
        costo, (x, y), camino = heapq.heappop(heap)
        if (x, y) == meta:
            return camino
        if (x, y) in visitados:
            continue
        visitados.add((x, y))
        for dx, dy in movimientos:
            nx, ny = x + dx, y + dy
            if dentro(nx, ny) and laberinto[nx][ny] == 0:
                nuevo_costo = costo + 1 + heuristica((nx, ny), meta)
                heapq.heappush(heap, (nuevo_costo, (nx, ny), camino + [(nx, ny)]))
    return None

print("Camino BFS:", len(bfs()))
print("Camino DFS:", len(dfs()))
print("Camino A*:", len(a_estrella()))
