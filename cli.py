import argparse
from ada.grid import GridMap
from ada.agent import DeliveryAgent

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--map", required=True)
    parser.add_argument("--algorithm", choices=["bfs", "ucs", "astar"], default="astar")
    parser.add_argument("--dynamic", action="store_true")
    args = parser.parse_args()

    grid = GridMap.from_file(args.map)
    agent = DeliveryAgent(grid)
    if args.dynamic:
        result = agent.act_with_replanning(frame_dir="frames")
    else:
        path_result = agent.plan_once()
        print("Path:", path_result[0])
        print("Cost:", path_result[1])
        print("Nodes expanded:", path_result[2])
