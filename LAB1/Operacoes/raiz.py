from typing import Union
class Raiz:

    def __init__(self, x:float):
        """
        :param x: O valor base para calcular a raiz quadrada.
        """
        self.x = x
        
    def executar(self)-> Union[float, str]:
        if self.x < 0:
            return "error:negative number"
        else:
            return self.x ** 0.5