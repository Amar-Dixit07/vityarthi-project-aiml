import os
import matplotlib.pyplot as plt

def save_frame(gridmap, planned_path=None, trace=None, frame_dir='frames', step_idx=0):
    os.makedirs(frame_dir, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6,6))
    R,C = gridmap.R, gridmap.C
    mat = [[0 if gridmap.grid[r][c] is None else gridmap.grid[r][c] for c in range(C)] for r in range(R)]
    ax.imshow(mat, interpolation='nearest')
    if planned_path:
        xs = [c for r,c in planned_path]
        ys = [r for r,c in planned_path]
        ax.plot(xs, ys, marker='o', color='blue')
    if trace:
        xs = [c for r,c in trace]
        ys = [r for r,c in trace]
        ax.scatter(xs, ys, color='red')
    t = step_idx
    for mob in gridmap.moving_obstacles:
        pos = mob.position_at(t)
        if pos:
            ax.scatter(pos[1], pos[0], marker='s', color='black')
    ax.set_title(f'Step {step_idx}')
    plt.savefig(os.path.join(frame_dir, f'frame_{step_idx:03d}.png'))
    plt.close(fig)
