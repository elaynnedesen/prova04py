if __name__ == "__main__":
    inicio = int(input("Informe o início do intervalo (inteiro): "))
    fim = int(input("Informe o fim do intervalo (inteiro): "))

    # Garante ordem crescente
    if inicio > fim:
        inicio, fim = fim, inicio

    soma = 0
    for n in range(inicio, fim + 1):
        if n % 2 == 0:
            soma += n
    else:
        if soma == 0:
            print("Não há números pares no intervalo.")

    print(f"Soma dos números pares: {soma}")
