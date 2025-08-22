def interpretar_letra(letra):
    letra = letra.upper()  # Converte para maiúscula para facilitar
    alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    if letra not in alfabeto:
        return "Caractere inválido. Digite apenas uma letra do alfabeto."

    posicao = alfabeto.index(letra) + 1
    valor_ascii = ord(letra)
    tipo = 'Vogal' if letra in 'AEIOU' else 'Consoante'

    return f"""
    Letra: {letra}
    Posição no alfabeto: {posicao}
    Valor ASCII: {valor_ascii}
    Tipo: {tipo}
    """

# Programa principal
print("=== Interpretador de Letras do Alfabeto ===")
entrada = input("Digite uma letra: ")

# Validação: apenas um caractere e letra
if len(entrada) != 1 or not entrada.isalpha():
    print("Erro: Por favor, digite apenas UMA letra.")
else:
    resultado = interpretar_letra(entrada)
    print(resultado)
