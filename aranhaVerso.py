nomeAranha = input(("Qual é o nome do seu aranha? "))
terraAranha = input(("Qual terra o seu aranha é? "))
print(f"Boas vindas {nomeAranha} da terra {terraAranha} a Sociedade Aranha")

# ANO MORADIA
anoPicado = int(input("Em que ano seu aranha foi picado? "))
calculoAno = 2026 - anoPicado
print(f"O seu aranha foi picado em {calculoAno}! ")

# Multiverso
idadeMiles = int(input("Qual é a idade do Miles Morales? "))
idadePeter = int(input("Qual é a idade de Peter Parker? "))
somaIdades = idadeMiles + idadePeter
print(f"Juntos voces tem {somaIdades} anos de experiencia! ")

# Lancador de teia
fluidoTeia = float(input("Capacidade do cartucho ml: "))
gastoBalancada = float(input("Gasto por balanço ml: "))
estabilidadeAtual = fluidoTeia / gastoBalancada
print(f"O aranha pode se balancar {estabilidadeAtual}")

# Estabilidade Molecular
nivelGlitch = int(input("Nivel de glitch (0-100) : "))
calculoGlitch =  100 - nivelGlitch
print(f"Estabilidade atual: {calculoGlitch}")