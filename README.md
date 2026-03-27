Calculadora de Expressões RPN com Analisador Léxico baseado em AFD

Este trabalho implementa uma calculadora de expressões RPN  utilizando um analisador léxico baseado em AFD.
O sistema lê expressões em arquivo de texto, analisa os tokens, executa as operações e gera código Assembly ARMv7 compatível com simuladores como CPULATOR.

## Funcionamento
1 - O código lê um arquivo de texto contendo uma expressão por linha, todas escritas em formato RPN.
2 - Cada expressão é processada pelo analisador léxico (lexer.py), que converte a expressão em tokens.
3 - Os tokens são validados e processados pelo executor (executor.py), que implementa a lógica da pilha RPN.
4 - O gerador de Assembly (assembly.py) converte os tokens válidos em código ARMv7.

## Operações Suportadas
Operadores: +, -, *, /, // (divisão inteira), %, ^
Parênteses: ( e ) com suporte a aninhamento
Operações de Memória:
RES → Último resultado
MEM → Memória persistente entre expressões
Variáveis alfabéticas (atribuição e leitura)
Números: Inteiros ou float (positivo e negativo, 2 casas decimais de precisão)

## Uso
Todos os arquivos do projeto estão no mesmo diretório:

main.py → script principal
lexer.py → analisador léxico
executor.py → executor de expressões RPN
assembly.py → gerador de Assembly ARMv7
Arquivos de teste .txt → expressões em RPN

## Executando 
python main.py teste1.txt

O script irá:

Exibir cada linha processada
Mostrar os tokens
Mostrar o resultado da expressão

## Exemplo de saída:
Linha 1: ((1 2 +) (3 4 +) *)
Tokens: [Token(LPAREN, '('), Token(LPAREN, '('), Token(NUMBER, '1'), Token(NUMBER, '2'), Token(OPERATOR, '+'), Token(RPAREN, ')'), Token(LPAREN, '('), Token(NUMBER, '3'), Token(NUMBER, '4'), Token(OPERATOR, '+'), Token(RPAREN, ')'), Token(OPERATOR, '*'), Token(RPAREN, ')')]

## Arquivos Gerados
saida.txt → Todos os tokens válidos de cada linha da execução
saida.s → Código Assembly ARMv7 correspondente às operações

## Formato das Expressões
O arquivo de teste deve conter operações em RPN:

(3 4 +)
(10 2 -)