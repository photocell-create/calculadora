saida = " "
def adicao (num1,num2):
    return num1 + num2

    
def subtracao (num1, num2):
    return num1 - num2

def multiplicacao (num1,num2):
    return num1*num2

def divisao (num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Não foi possível realizar a divisão por 0"

def calculadora (num1,num2, operacao):
    if operacao in ("+", "soma", "adicao", "adição", "somar"):
        resultado = adicao (num1, num2)
    elif operacao in ("-", "subtracao", "subtração", "subtrair"):
        resultado = subtracao (num1, num2)
    elif operacao in ("*", "x", "multiplicacao", "multiplicação", "multiplicar"):
        resultado = multiplicacao (num1, num2)
    elif operacao in ("/", ":", "divisao", "dividir", "divisão"):
        resultado = divisao (num1, num2)
    else: 
        resultado = "operação inválida"
    return resultado

while saida.lower() != "n":
    try: 
        num1 = int(input("digite o primeiro número: "))
        num2 = int(input("digite o segundo número: "))
        operacao = input("Digite a operação (+, -, *, /, ou por extenso): ")

        resultado = calculadora (num1, num2, operacao)
        print ("Resultado da operação é: ", {resultado})

    except ValueError:
        (print("Erro: Por favor, digite números válidos."))

    saida = input("deseja continuar? aperte 'n' para encerrar, se não aperte 's' para continuar")
print ("programa encerrado")    