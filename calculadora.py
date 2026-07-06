# a = 20
# b = 7
a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))

soma = a + b
subtracao = a - b
multiplicacao = a * b
divisao = a / b
exponenciacao = a ** b
resto = a % b

print(f"{a} + {b} = {soma:.2}")
print(f"{a} - {b} = {subtracao:.2f}")
print(f"{a} * {b} = {multiplicacao:.2f}")
print(f"{a} / {b} = {divisao:.2f}")
print(f"{a} ** {b} = {exponenciacao:.2f}")
print(f"{a} % {b} = {resto:.2f}")