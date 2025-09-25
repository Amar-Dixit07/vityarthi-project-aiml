from .search import astar
from .local_replan import hill_climb_replan

class DeliveryAgent:
    def __init__(self, gridmap):
        self.map = gridmap
        self.time = 0

    def plan_once(self):
        return astar(self.map)

    def act_with_replanning(self, frame_dir=None, max_steps=200):
        seed_path, _, _ = self.plan_once()
        if not seed_path:
            print("No path found")
            return None
        path = seed_path[:]
        t = 0
        while t < max_steps and t < len(path):
            pos = path[t]
            collision = False
            for mob in self.map.moving_obstacles:
                if mob.position_at(t) == pos:
                    collision = True
                    break
            if collision:
                subpath, score, _ = hill_climb_replan(self.map, path[t:], start_time=t)
                path = path[:t] + subpath
            t += 1
        total_cost = sum(self.map.cost(r,c) for r,c in path)
        return {'path': path, 'cost': total_cost}
