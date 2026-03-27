from lexer import tokenize, Token, LexerError
from lexer import TOKEN_LPAREN, TOKEN_RPAREN, TOKEN_NUMBER, TOKEN_OPERATOR
from lexer import TOKEN_KEYWORD, TOKEN_IDENTIFIER


def test_soma_simples():
    tokens = tokenize("(3.14 2.0 +)")
    esperado = [
        Token(TOKEN_LPAREN, '('),
        Token(TOKEN_NUMBER, '3.14'),
        Token(TOKEN_NUMBER, '2.0'),
        Token(TOKEN_OPERATOR, '+'),
        Token(TOKEN_RPAREN, ')'),
    ]
    assert tokens == esperado, f"Falhou: {tokens}"
    print("PASS: test_soma_simples")


def test_operadores_basicos():
    for op in ['+', '-', '*', '/', '%', '^']:
        tokens = tokenize(f"(5 3 {op})")
        assert tokens[3] == Token(TOKEN_OPERATOR, op), f"Falhou para operador {op}"
    print("PASS: test_operadores_basicos")


def test_divisao_inteira():
    tokens = tokenize("(10 3 //)")
    assert tokens[3] == Token(TOKEN_OPERATOR, '//'), f"Falhou: {tokens}"
    print("PASS: test_divisao_inteira")


def test_numero_negativo():
    tokens = tokenize("(-3.5 2 +)")
    assert tokens[1] == Token(TOKEN_NUMBER, '-3.5'), f"Falhou: {tokens}"
    print("PASS: test_numero_negativo")


def test_numero_inteiro():
    tokens = tokenize("(42 7 *)")
    assert tokens[1] == Token(TOKEN_NUMBER, '42'), f"Falhou: {tokens}"
    print("PASS: test_numero_inteiro")


def test_res():
    tokens = tokenize("(5 RES)")
    assert tokens[1] == Token(TOKEN_NUMBER, '5'), f"Falhou: {tokens}"
    assert tokens[2] == Token(TOKEN_KEYWORD, 'RES'), f"Falhou: {tokens}"
    print("PASS: test_res")


def test_mem_armazenar():
    tokens = tokenize("(10.5 CONTADOR)")
    assert tokens[1] == Token(TOKEN_NUMBER, '10.5'), f"Falhou: {tokens}"
    assert tokens[2] == Token(TOKEN_IDENTIFIER, 'CONTADOR'), f"Falhou: {tokens}"
    print("PASS: test_mem_armazenar")


def test_mem_ler():
    tokens = tokenize("(CONTADOR)")
    assert tokens[1] == Token(TOKEN_IDENTIFIER, 'CONTADOR'), f"Falhou: {tokens}"
    print("PASS: test_mem_ler")


def test_expressao_aninhada():
    tokens = tokenize("((3 4 +) (2 5 *) /)")
    tipos = [t.tipo for t in tokens]
    esperado = [
        TOKEN_LPAREN, TOKEN_LPAREN, TOKEN_NUMBER, TOKEN_NUMBER, TOKEN_OPERATOR,
        TOKEN_RPAREN, TOKEN_LPAREN, TOKEN_NUMBER, TOKEN_NUMBER, TOKEN_OPERATOR,
        TOKEN_RPAREN, TOKEN_OPERATOR, TOKEN_RPAREN,
    ]
    assert tipos == esperado, f"Falhou: {tipos}"
    print("PASS: test_expressao_aninhada")


def test_aninhamento_profundo():
    tokens = tokenize("(((1 2 +) (3 4 *) -) 5 /)")
    assert tokens[0].tipo == TOKEN_LPAREN
    assert tokens[-1].tipo == TOKEN_RPAREN
    print("PASS: test_aninhamento_profundo")


#Testes de entradas inválidas

def test_caractere_invalido():
    try:
        tokenize("(3.14 2.0 &)")
        assert False, "Deveria ter lançado LexerError"
    except LexerError:
        pass
    print("PASS: test_caractere_invalido")


def test_numero_malformado_dois_pontos():
    try:
        tokenize("(3.14.5 2 +)")
        assert False, "Deveria ter lançado LexerError"
    except LexerError:
        pass
    print("PASS: test_numero_malformado_dois_pontos")


def test_numero_com_virgula():
    try:
        tokenize("(3,45 2 +)")
        assert False, "Deveria ter lançado LexerError"
    except LexerError:
        pass
    print("PASS: test_numero_com_virgula")


def test_identificador_minusculo():
    try:
        tokenize("(10 contador)")
        assert False, "Deveria ter lançado LexerError"
    except LexerError:
        pass
    print("PASS: test_identificador_minusculo")


def test_ponto_isolado():
    try:
        tokenize("(. 2 +)")
        assert False, "Deveria ter lançado LexerError"
    except LexerError:
        pass
    print("PASS: test_ponto_isolado")


if __name__ == "__main__":
    test_soma_simples()
    test_operadores_basicos()
    test_divisao_inteira()
    test_numero_negativo()
    test_numero_inteiro()
    test_res()
    test_mem_armazenar()
    test_mem_ler()
    test_expressao_aninhada()
    test_aninhamento_profundo()
    test_caractere_invalido()
    test_numero_malformado_dois_pontos()
    test_numero_com_virgula()
    test_identificador_minusculo()
    test_ponto_isolado()
    print("\nTodos os testes passaram!")
