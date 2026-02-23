class Somar:
    def __init__(self, x:float, y:float):
        """
        :param x: O primeiro valor da soma.
        :param y: O segundo valor da soma.
        """
        self.x = x
        self.y = y
        self.res = 0

    def executar(self) -> float:
        self.res = self.x + self.y
        return self.res