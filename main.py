import sys
from lexer import tokenize
from assembly import AssemblyGenerator, ler_arquivo


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo.txt>")
        return

    nome_arquivo = sys.argv[1]
    linhas = ler_arquivo(nome_arquivo)

    all_tokens = []
    for i, linha in enumerate(linhas):
        tokens = tokenize(linha)
        print(f"Linha {i + 1}: {linha}")
        print(f"  Tokens: {tokens}")
        all_tokens.append(tokens)

    gen = AssemblyGenerator()
    asm = gen.generate_full(all_tokens)

    saida = nome_arquivo.rsplit('.', 1)[0] + ".s"
    with open(saida, "w") as f:
        f.write(asm)
    print(f"\nAssembly gerado em '{saida}'")

    #Salva vetor de tokens
    saida_tokens = nome_arquivo.rsplit('.', 1)[0] + "_tokens.txt"
    with open(saida_tokens, "w") as f:
        for i, tokens in enumerate(all_tokens):
            f.write(f"Linha {i + 1}: {tokens}\n")
    print(f"Tokens salvos em '{saida_tokens}'")


if __name__ == "__main__":
    main()
