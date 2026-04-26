num1 = float(input("Digite um número:"))
operacao = input("escolha um operador:(+, -, *, /)")
num2 = float(input("Digite outro número:"))
if operacao == "+":
 print (num1 + num2)
elif operacao == "-":
 print (num1 - num2)
elif operacao == "*":
 print (num1 * num2)
elif operacao == "/":
 print (num1 / num2)
else: print("Operação inválida")