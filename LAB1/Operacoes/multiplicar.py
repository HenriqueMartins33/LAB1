class Multiplicar:
    def __init__(self, x:float, y:float):
        """
        :param x: O primeiro fator da multiplicação.
        :param y: O segundo fator da multiplicação.
        """
        self.x = x
        self.y = y

    def executar(self)-> float:
        return self.x * self.y