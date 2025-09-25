import math
from collections import deque
from heapq import heappush, heappop

def bfs(gridmap):
    start, goal = gridmap.start, gridmap.goal
    frontier = deque([start])
    came_from = {start: None}
    nodes = 0
    while frontier:
        cur = frontier.popleft()
        nodes += 1
        if cur == goal:
            break
        for n in gridmap.neighbors(*cur):
            if n not in came_from:
                frontier.append(n)
                came_from[n] = cur
    # reconstruct path
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()
    cost = sum(gridmap.cost(r,c) for r,c in path)
    return path, cost, nodes

def uniform_cost(gridmap):
    start, goal = gridmap.start, gridmap.goal
    frontier = []
    heappush(frontier, (0, start))
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes = 0
    while frontier:
        cur_cost, cur = heappop(frontier)
        nodes += 1
        if cur == goal:
            break
        for n in gridmap.neighbors(*cur):
            new_cost = cur_cost + gridmap.cost(*n)
            if n not in cost_so_far or new_cost < cost_so_far[n]:
                cost_so_far[n] = new_cost
                heappush(frontier, (new_cost, n))
                came_from[n] = cur
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()
    cost = sum(gridmap.cost(r,c) for r,c in path)
    return path, cost, nodes

def astar(gridmap, start=None, goal=None):
    start = start or gridmap.start
    goal = goal or gridmap.goal

    def heuristic(a, b):
        (r1,c1),(r2,c2) = a,b
        min_cost = min([gridmap.grid[r][c] for r in range(gridmap.R) for c in range(gridmap.C) if gridmap.grid[r][c] is not None])
        return (abs(r1-r2) + abs(c1-c2)) * min_cost

    frontier = []
    heappush(frontier, (heuristic(start,goal), 0, start))
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes = 0

    while frontier:
        _, g, cur = heappop(frontier)
        nodes += 1
        if cur == goal:
            break
        for n in gridmap.neighbors(*cur):
            new_g = g + gridmap.cost(*n)
            if n not in cost_so_far or new_g < cost_so_far[n]:
                cost_so_far[n] = new_g
                f = new_g + heuristic(n, goal)
                heappush(frontier, (f, new_g, n))
                came_from[n] = cur

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()
    cost = sum(gridmap.cost(r,c) for r,c in path)
    return path, cost, nodes
