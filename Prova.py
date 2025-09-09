nome = input("Digite o nome do paciente: ")
peso = float(input("Digite o peso em quilogramas(kg):  "))
altura = float(input("Digite a altura em metros(m): "))
IMC = peso / (altura*altura)
print("Indice de massa corporal: ",IMC)


if IMC < 18.5:
    print (nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Abaixo do peso.")

elif IMC >=18.5 and IMC <=24.9:
    print (nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Peso normal.")

elif IMC >=25.0 and IMC <=29.9:
    print(nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Sobrepeso.")

elif IMC >=30.0 and IMC <=34.9:
    print(nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Obesidade 1º grau.")

elif IMC >=35.0 and IMC <=39.9:
     print(nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Obesidade 2º grau.")

elif IMC >=40.0:
    print(nome, "apresenta índice de massa corporal:",IMC,"e Classificação: Obesidade 3º grau.")
