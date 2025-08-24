# Programa básico em Python para operações matemáticas simples

# Solicita ao usuário que digite um número
numero1 = float(input("Digite o primeiro número: "))

# Solicita ao usuário que digite outro número
numero2 = float(input("Digite o segundo número: "))

# Realiza a soma dos dois números
soma = numero1 + numero2

# Realiza a subtração do primeiro pelo segundo
subtracao = numero1 - numero2

# Realiza a multiplicação dos dois números
multiplicacao = numero1 * numero2

# Realiza a divisão do primeiro pelo segundo
# (atenção: se numero2 for 0, isso vai dar erro!)
divisao = numero1 / numero2

# Mostra os resultados na tela
print("\nResultados das operações:")
print("Soma:", soma)                 # Exibe a soma
print("Subtração:", subtracao)       # Exibe a subtração
print("Multiplicação:", multiplicacao) # Exibe a multiplicação
print("Divisão:", divisao)           # Exibe a divisão
