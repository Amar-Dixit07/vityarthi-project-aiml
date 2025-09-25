from ada.grid import GridMap

def test_grid_init():
    grid = [[1,1],[1,1]]
    gmap = GridMap(grid, (0,0),(1,1))
    assert gmap.in_bounds(0,0)
    assert not gmap.in_bounds(2,2)
    assert gmap.cost(0,0) == 1
