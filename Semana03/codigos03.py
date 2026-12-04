## Dia 22 - Inicio da terceira semana conforme o cronograma.

# total = 0
# for i in range(3):
#     valor = float(input("Valor da peça: "))
#     total = total + 50
# print(f"Total: R$ {total:.2f}")

## Dia 23 - Refazendo o exercio anterior de uma forma mais simplificada para ajudar a fixar.

  #Print 3 vezes para exemplificar oque o "for" faz sozinho sem repetir o codigo.

# print ("Olá")
# print ("Olá")
# print ("Olá")

  # O "for" vai fazer isso com um codigo só, pq se eu precisasse de "100x olá" não vou precisar de 100 linhas de codigo.

# for vez in range(3):
#     print("Olá")

 # O "for" vai mostrar 3 vezes o que esta na gaveta que é o "vez" porem o "range" inicia a contagem a partir do 0...

# for vez in range(3):
#     print(vez)

 # Mesmo codigo para contar a partir do 1, para isso no print eu adiciono + 1.

# for vez in range (3):
#     print(vez+1)

## Exemplo de como o recuo faz a diferença, o que esta dentro vai rodar o for 3 vezes que é o range(3), e depois vai rodar o print.

# for vez in range(3):
#     print("dentro")
# print("fora")

## com o recuo dentro do for, ele intercala os prints rodando ambos 3x.

# for vez in range(3):
#     print("dentro")
#     print("fora")

## Como o for funciona contando as "voltas"  gaveta total é 0, entao a cada "volta" ele conta ex: 1ª 0+10 = 10, 2ª 10+10=20... Se tirar o print do for o resultado vai ser 30 pois vai rodar e somar todas voltas e mostrar o print.

# total = 0
# for vez in range(3):
#     total = total + 10
#     print(total)

## Para treinar o print com buracos

# nome = "Marcos"
# total = 60
# print(f"{nome}, seu total: R$ {total:.1f}")

## Juntando os dois exercicios do dia:

# total = 0
# for peca in range(3):
#     valor = float(input("Valor da peça: "))
#     total = total + valor
# print(f"Total: R$ {total:.2f}")

 ## Dia 24

# Teste para aprendizagem

# pecas = [10, 20, 30]
# for valor in pecas:
#     print(valor)  

# Treino:

# pecas = [10, 20, 30, 40]
# total = 0
# for valor in pecas:
#     total = total + valor
# print(f"Total: R$ {total:.2f}")

 ## Dia 25

# pecas = [10, 20, 30]

# total = 0
# for valor in pecas:
#     total = total + valor

# quantidade = ______
# media = ______ / ______

# print(f"Total: R$ {total:.2f}")
# print(f"Média: R$ {media:.2f}")

 ## Dia 26

#testes

# pecas = [10, 20, 30]
# print(len(pecas))

# quantidade = len(pecas)
# print(quantidade)

# total = 0
# for valor in pecas:
#     total = total + valor
# print(total)

# media = total / quantidade
# print(media)

## Codigo de teste completo

# pecas = [10, 20, 30]
# quantidade = len(pecas)

# total = 0
# for valor in pecas:
#     total = total + valor

# media = total / quantidade
# print(f"Média: R$ {media:.2f}")

 ## Dia 27

 # Revisando todo o LEN

# pecas = [5, 15, 25, 35, 45]
# print(len(pecas))

# pecas = [10, 20, 30]
# quantidade = len(pecas)
# print(quantidade)

# pecas = [10, 20, 30, 40]
# total = 100
# print(total / 3)
# print(total / len(pecas))

# pecas = [10, 20, 30, 40]

# total = 0
# for valor in pecas:
#     total = total + valor

# quantidade = len(pecas)
# media = total / quantidade
# print(media)


# Exercicio

# 1. Guardar: a lista com o valor de cada peça [10, 20, 30, 40]
# 2. Somar: criar a gaveta total em zero, e a cada volta do for somar o item da volta
# 3. Contar: guardar na gaveta quantidade o número de itens da lista
# 4. Calcular: guardar na gaveta media o total dividido pela quantidade
# 5. Mostrar: a média com 2 casas decimais

# pecas = [10, 20, 30 ,40]

# total = 0

# for quantidade in pecas:
#     total = total + quantidade

# unidades = len(pecas)
# media = total / unidades
# print (f"Media: R$ {media:.2f}")

 #for somou a lista na identação total = total + quantidade para somar.
 #len contou a quantidade de itens da lista
 #print tirou a media entre a soma da lista (for) e a quantidade (len)
 #print (f) define o texto dentro das "" uma string para printar daquele jeito.
 #{:.2f} antes dos dois pontos a gaveta que eu quero chamar para printar apos o f"" e o .2f é duas casas decimais apos o ponto.
 # apos o print tudo sempre dentro do ()

 ## Dia 28

# pecas = [10, 20, 30]
# for valor in pecas:
#     print(valor, valor > 15)

# pecas = [10, 20, 30]

# caras = 0
# for valor in pecas:
#     if valor > 15:
#         caras = caras + 1
# print (f"Peças acima de R$ 15: {caras}")

pecas = [10, 20, 30]

for valor in pecas:
    caras = 0
    if valor > 15:
        caras = caras + 1
print(f"Peças acima de R$ 15: {caras}")