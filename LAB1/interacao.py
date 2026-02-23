import Operacoes.raiz as raiz
import Operacoes.somar as somar
import Operacoes.dividir as dividir
import Operacoes.multiplicar as multiplicar
import Operacoes.subtrair as subtrair

class Interacao:

    def __init__(self):
        pass

    def execute(self)-> None:
        print("Preciso que introduza dois valores:")
        x:float = float(input("x="))
        y:float = float(input("y="))
        s:object = raiz.Raiz(x)
        res = s.executar()
        print("O valor da operação raiz quadrada é:", res)
        s:object = somar.Somar(x,y)
        res = s.executar()
        print("O valor da operação somar é:", res)
        s:object = dividir.Dividir(x,y)
        res = s.executar()
        print("O valor da operação divisão é:",res)
        s:object = multiplicar.Multiplicar(x,y)
        res = s.executar()
        print("O valor da operação multiplicação é:", res)
        s:object = subtrair.Subtrair(x,y)
        res = s.executar()
        print("O valor da operação subtração é:", res)

