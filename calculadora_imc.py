def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 24.9:
        return "Peso normal"
    elif imc < 29.9:
        return "Sobrepeso"
    elif imc < 34.9:
        return "Obesidade Grau I"
    elif imc < 39.9:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau III"

def main():
    while True:
        print("\n=== Calculadora de IMC ===")
        try:
            peso = float(input("Digite seu peso em kg: "))
            altura = float(input("Digite sua altura em metros: "))

            if peso <= 0 or altura <= 0:
                print("Peso e altura devem ser maiores que zero.")
                continue

            imc = calcular_imc(peso, altura)
            classificacao = classificar_imc(imc)

            print(f"\nSeu IMC é: {imc:.2f}")
            print(f"Classificação: {classificacao}")
        except ValueError:
            print("Erro: Por favor, digite valores numéricos válidos.")
            continue

        # Pergunta se quer repetir
        repetir = input("\nDeseja calcular novamente? (s/n): ").strip().lower()
        if repetir != 's':
            print("Encerrando a calculadora. Até mais!")
            break

if __name__ == "__main__":
    main()
