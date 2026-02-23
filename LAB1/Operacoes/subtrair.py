class Subtrair:
    def __init__(self, x:float, y:float):
        """
        :param x: O valor base.
        :param y: O valor a subtrair.
        """
        self.x = x
        self.y = y
        self.res = 0

    def executar(self) -> float:
        self.res = self.x - self.y
        return self.res