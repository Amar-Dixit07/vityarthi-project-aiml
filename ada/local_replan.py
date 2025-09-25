import random
import math
from .search import astar

PENALTY = 1000

def path_cost_with_penalty(path, gridmap, start_time=0):
    cost = 0
    for t, (r,c) in enumerate(path, start=start_time):
        cost += gridmap.cost(r,c)
        for mob in gridmap.moving_obstacles:
            pos = mob.position_at(t)
            if pos == (r,c):
                cost += PENALTY
    return cost

def hill_climb_replan(gridmap, initial_path, start_time=0, iterations=200, restarts=5, simulated_annealing=False):
    best_path = initial_path[:]
    best_score = path_cost_with_penalty(best_path, gridmap, start_time)
    nodes_expanded = 0
    for restart in range(restarts):
        current = best_path[:]
        current_score = best_score
        for it in range(iterations):
            if len(current) <= 4:
                break
            i = random.randint(0, max(0,len(current)-3))
            j = random.randint(i+1, len(current)-1)
            a = current[i]
            b = current[j]
            submap = gridmap
            subpath, _, nodes = astar(submap, start=a, goal=b)
            nodes_expanded += nodes
            if subpath is None:
                continue
            new_path = current[:i] + subpath + current[j+1:]
            new_score = path_cost_with_penalty(new_path, gridmap, start_time)
            accept = False
            if new_score < current_score:
                accept = True
            elif simulated_annealing:
                T = max(0.001, 1.0 - it/iterations)
                if random.random() < math.exp((current_score - new_score)/T):
                    accept = True
            if accept:
                current = new_path
                current_score = new_score
                if current_score < best_score:
                    best_score = current_score
                    best_path = current[:]
    return best_path, best_score, nodes_expanded
