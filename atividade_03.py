qtd_alunos = int(input("quantos alunos? "))

for i in range(qtd_alunos):
    nota1 = float(input("insira a nota 1: "))
    nota2 = float(input("insira a nota 2: "))
    nota3 = float(input("insira a nota 3: "))
    nota4 = float(input("insira a nota 4: "))

    resultado = (nota1 + nota2 + nota3 + nota4) / 4

    print("média: ",resultado)

    if resultado >= 7:
        print("aprovado")
    else:
        if resultado >= 5 < 7:
            print("recuperação")
        else:
            print("reprovado")