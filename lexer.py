# Tipos de tokens
TOKEN_LPAREN = "LPAREN"
TOKEN_RPAREN = "RPAREN"
TOKEN_NUMBER = "NUMBER"
TOKEN_OPERATOR = "OPERATOR"
TOKEN_KEYWORD = "KEYWORD"    # RES
TOKEN_IDENTIFIER = "IDENTIFIER"  # nomes de memória 


class LexerError(Exception):
    pass


class Token:
    def __init__(self, tipo, valor):
        self.tipo = tipo
        self.valor = valor

    def __repr__(self):
        return f"Token({self.tipo}, {self.valor!r})"

    def __eq__(self, other):
        if isinstance(other, Token):
            return self.tipo == other.tipo and self.valor == other.valor
        return False


def tokenize(linha):
    #Analisa uma linha e retorna lista de tokens usando AFD com estados-função.
    tokens = []
    pos = 0
    while pos < len(linha):
        c = linha[pos]
        if c == ' ' or c == '\t' or c == '\r' or c == '\n':
            pos += 1
        elif c == '(':
            tokens.append(Token(TOKEN_LPAREN, '('))
            pos += 1
        elif c == ')':
            tokens.append(Token(TOKEN_RPAREN, ')'))
            pos += 1
        elif c.isdigit():
            token, pos = estado_numero(linha, pos)
            tokens.append(token)
        elif c == '.':
            raise LexerError(f"Número malformado: ponto sem dígito antes na posição {pos}")
        elif c == '-':
            #Negativo se: início, após '(' ou após operador
            if _espera_operando(tokens):
                if pos + 1 < len(linha) and (linha[pos + 1].isdigit() or linha[pos + 1] == '.'):
                    token, pos = estado_numero_negativo(linha, pos)
                    tokens.append(token)
                else:
                    token, pos = estado_operador(linha, pos)
                    tokens.append(token)
            else:
                token, pos = estado_operador(linha, pos)
                tokens.append(token)
        elif c in '+*%^':
            token, pos = estado_operador(linha, pos)
            tokens.append(token)
        elif c == '/':
            token, pos = estado_operador(linha, pos)
            tokens.append(token)
        elif c.isalpha():
            token, pos = estado_palavra(linha, pos)
            tokens.append(token)
        else:
            raise LexerError(f"Caractere inválido '{c}' na posição {pos}")
    return tokens


def _espera_operando(tokens):
    #Retorna True se o próximo token deveria ser um operando (número/variável)
    if not tokens:
        return True
    ultimo = tokens[-1]
    return ultimo.tipo == TOKEN_LPAREN or ultimo.tipo == TOKEN_OPERATOR


#Estados do AFD implementados como funções

def estado_numero(linha, pos):
    #Estado inicial para reconhecimento de número (começa com dígito)
    numero = ""
    tem_ponto = False
    numero, pos, tem_ponto = estado_parte_inteira(linha, pos, numero, tem_ponto)
    if pos < len(linha) and linha[pos] == '.':
        numero += '.'
        pos += 1
        tem_ponto = True
        numero, pos = estado_parte_decimal(linha, pos, numero)
        #Verifica se há outro ponto (ex: 3.14.5)
        if pos < len(linha) and linha[pos] == '.':
            raise LexerError(f"Número malformado: segundo ponto na posição {pos}")
    return Token(TOKEN_NUMBER, numero), pos


def estado_numero_negativo(linha, pos):
    #Estado para número negativo (começa com '-')
    numero = "-"
    pos += 1  #consome o '-'
    if pos >= len(linha) or not linha[pos].isdigit():
        raise LexerError(f"Número negativo malformado na posição {pos}")
    tem_ponto = False
    numero, pos, tem_ponto = estado_parte_inteira(linha, pos, numero, tem_ponto)
    if pos < len(linha) and linha[pos] == '.':
        numero += '.'
        pos += 1
        tem_ponto = True
        numero, pos = estado_parte_decimal(linha, pos, numero)
        if pos < len(linha) and linha[pos] == '.':
            raise LexerError(f"Número malformado: segundo ponto na posição {pos}")
    return Token(TOKEN_NUMBER, numero), pos


def estado_parte_inteira(linha, pos, numero, tem_ponto):
    #Estado: lendo dígitos da parte inteira
    while pos < len(linha) and linha[pos].isdigit():
        numero += linha[pos]
        pos += 1
    return numero, pos, tem_ponto


def estado_parte_decimal(linha, pos, numero):
    #Estado: lendo dígitos da parte decimal (após o ponto).
    if pos >= len(linha) or not linha[pos].isdigit():
        raise LexerError(f"Número malformado: ponto sem dígitos decimais na posição {pos}")
    while pos < len(linha) and linha[pos].isdigit():
        numero += linha[pos]
        pos += 1
    return numero, pos


def estado_operador(linha, pos):
    #Estado para reconhecimento de operadores
    c = linha[pos]
    if c == '/':
        return estado_operador_barra(linha, pos)
    elif c in '+-*%^':
        return Token(TOKEN_OPERATOR, c), pos + 1
    else:
        raise LexerError(f"Operador inválido '{c}' na posição {pos}")


def estado_operador_barra(linha, pos):
    #Estado para '/' — pode ser divisão real ou divisão inteira '//'
    pos += 1  # consome primeiro '/'
    if pos < len(linha) and linha[pos] == '/':
        return Token(TOKEN_OPERATOR, '//'), pos + 1
    return Token(TOKEN_OPERATOR, '/'), pos


def estado_palavra(linha, pos):
    #Estado para reconhecimento de palavras (keywords e identificadores)
    palavra = ""
    palavra, pos = estado_lendo_letras(linha, pos, palavra)
    if palavra == "RES":
        return Token(TOKEN_KEYWORD, "RES"), pos
    elif palavra.isupper():
        return Token(TOKEN_IDENTIFIER, palavra), pos
    else:
        raise LexerError(f"Identificador inválido '{palavra}' na posição {pos} (deve ser maiúsculo)")


def estado_lendo_letras(linha, pos, palavra):
    #Estado: acumulando letras de uma palavra.
    while pos < len(linha) and linha[pos].isalpha():
        palavra += linha[pos]
        pos += 1
    return palavra, pos
