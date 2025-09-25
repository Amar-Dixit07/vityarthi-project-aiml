class MovingObstacle:
    def __init__(self, schedule=None, unpredictable=False):
        """
        schedule: dict {time: (row,col)}
        unpredictable: bool, if True will simulate dynamic randomness
        """
        self.schedule = schedule or {}
        self.unpredictable = unpredictable

    def position_at(self, t):
        return self.schedule.get(t, None)
