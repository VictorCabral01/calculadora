numero_1 = int(input('Digite um numero: '))
operador = input('Digite um operador: ')
numero_2 = int(input('Digite um numero: '))


if operador == '+':
    print(F'Soma dos numeros {numero_1} + {numero_2} é {numero_1 + numero_2}')
elif operador == '-':
    print(F'Subtração dos numeros {numero_1} - {numero_2} é {numero_1 - numero_2}')
elif operador == '*':
    print(F'Multiplicação dos numeros {numero_1} * {numero_2} é {numero_1 * numero_2}')
elif operador == '/':
    print(F'Divisão dos numeros {numero_1} / {numero_2} é {numero_1 / numero_2}')        