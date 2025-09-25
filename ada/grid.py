class GridMap:
    def __init__(self, grid, start, goal, moving_obstacles=None):
        self.grid = grid
        self.R = len(grid)
        self.C = len(grid[0]) if self.R>0 else 0
        self.start = start
        self.goal = goal
        self.moving_obstacles = moving_obstacles or []

    @classmethod
    def from_file(cls, filename, moving_obstacles=None):
        start = goal = None
        grid = []
        with open(filename) as f:
            lines = [l.strip() for l in f if l.strip()]
        for r, line in enumerate(lines):
            row = []
            for c, tok in enumerate(line.split()):
                if tok == '#':
                    row.append(None)
                elif tok == 'S':
                    start = (r, c)
                    row.append(1)
                elif tok == 'G':
                    goal = (r, c)
                    row.append(1)
                else:
                    row.append(int(tok))
            grid.append(row)
        return cls(grid, start, goal, moving_obstacles)

    def in_bounds(self, r, c):
        return 0 <= r < self.R and 0 <= c < self.C

    def passable(self, r, c, t=None):
        if not self.in_bounds(r, c):
            return False
        if self.grid[r][c] is None:
            return False
        if t is not None:
            for mob in self.moving_obstacles:
                pos = mob.position_at(t)
                if pos == (r, c):
                    return False
        return True

    def cost(self, r, c):
        return self.grid[r][c]

    def neighbors(self, r, c):
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if self.in_bounds(nr, nc) and self.grid[nr][nc] is not None:
                yield (nr, nc)
