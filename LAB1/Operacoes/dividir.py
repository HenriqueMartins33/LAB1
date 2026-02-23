from typing import Union

class Dividir:
    def __init__(self, x:float, y:float):
        """
        :param x: O dividendo (numerador).
        :param y: O divisor (denominador).
        """
        self.x = x
        self.y = y
        self.res = 0

    def executar(self) -> Union[float, str]:
        try:
            self.res = self.x / self.y
        except ZeroDivisionError:
            return "error:dividing by zero"
        return self.res