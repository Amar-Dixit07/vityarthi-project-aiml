# Autonomous Delivery Agent

An implementation of an autonomous delivery agent that navigates a 2D grid city to deliver packages efficiently under static/dynamic obstacles and varying terrain costs.

## Features
- Grid-based environment with terrain costs
- Static + moving obstacles (deterministic or unpredictable)
- Search algorithms:
  - BFS, Uniform-Cost
  - A* with admissible heuristic
  - Local replanning (Hill-Climbing, Simulated Annealing)
- Experimental comparison: path cost, nodes expanded, runtime
- Dynamic replanning demo with visualization

## Requirements
- Python 3.8+
- matplotlib (optional, for visualization)

Install dependencies:
```bash
pip install -r requirements.txt
