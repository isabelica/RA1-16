import struct

_label_id = 0


def _next_label():
    #Função pra gerar labels únicos pros jumps
    global _label_id
    n = _label_id
    _label_id += 1
    return n


def _double_to_words(val):
    #Converte um double em duas palavras de 32 bits
    #pra armazenar constantes no assembly
    b = struct.pack('<d', val)
    lo = struct.unpack('<I', b[0:4])[0]
    hi = struct.unpack('<I', b[4:8])[0]
    return lo, hi


def ler_arquivo(nome_arquivo):
    #Lê um arquivo linha por linha e retorna só as linhas não vazias
    linhas = []
    with open(nome_arquivo, "r") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                linhas.append(linha)
    return linhas


class AssemblyGenerator:
    #Classe principal que gera o código assembly
    #Mantém o estado das instruções, dados, etc.
    def __init__(self):
        self.code = []        # instruções .text
        self.data = []        # seção .data
        self.data_labels = {} # label -> já emitido
        self.mem_vars = set() # variáveis de memória declaradas
        self.num_results = 0  # quantas linhas de resultado já temos
        self.vfp_sp = 0       # stack pointer virtual para registradores VFP d0-d15

    def _alloc_dreg(self):
        #Aloca o próximo registrador VFP double (d0 até d15)
        #É como um contador pra não usar o mesmo reg duas vezes
        r = self.vfp_sp
        if r > 15:
            raise RuntimeError("Registradores VFP esgotados (máx d15)")
        self.vfp_sp += 1
        return f"d{r}"

    def _free_dreg(self):
        #Libera o último registrador alocado
        self.vfp_sp -= 1

    def _emit(self, instr):
        self.code.append(instr)

    def _emit_label(self, label):
        self.code.append(f"{label}:")

    def _ensure_mem_var(self, name):
        #Garante que a variável de memória existe na seção .data
        #Se não cria ela com valor inicial 0.0
        if name not in self.mem_vars:
            self.mem_vars.add(name)
            self.data.append(f"var_{name}: .double 0.0")

    def _ensure_result_slot(self, idx):
        #Garante que o slot de resultado existe na seção .data
        #Pra armazenar os resultados das linhas
        label = f"result_{idx}"
        if label not in self.data_labels:
            self.data_labels[label] = True
            self.data.append(f"{label}: .double 0.0")

    def _load_double_constant(self, dreg, val_str):
        #Emite código pra carregar uma constante double em um registrador
        # Converte o valor e armazena na data section
        val = float(val_str)
        lo, hi = _double_to_words(val)
        lbl = _next_label()
        const_label = f"const_{lbl}"
        self.data.append(f"{const_label}: .word 0x{lo:08X}, 0x{hi:08X}")
        self._emit(f"    LDR R0, ={const_label}")
        self._emit(f"    VLDR {dreg}, [R0]")

    def process_line(self, tokens):
        #Processa uma linha de tokens e gera assembly.
        #Usa uma pilha pra avaliar expressões tipo pós-fixa
        #Retorna o dreg que contém o resultado final da linha.
        
        from lexer import TOKEN_LPAREN, TOKEN_RPAREN, TOKEN_NUMBER, TOKEN_OPERATOR
        from lexer import TOKEN_KEYWORD, TOKEN_IDENTIFIER

        self.vfp_sp = 0
        stack = []  # pilha de nomes de dreg

        for tok in tokens:
            if tok.tipo == TOKEN_LPAREN or tok.tipo == TOKEN_RPAREN:
                continue

            elif tok.tipo == TOKEN_NUMBER:
                # Carrega o número em um registrador novo
                dreg = self._alloc_dreg()
                self._load_double_constant(dreg, tok.valor)
                stack.append(dreg)

            elif tok.tipo == TOKEN_OPERATOR:
                # Aplica o operador aos dois últimos da pilha
                if len(stack) < 2:
                    raise RuntimeError(f"Pilha insuficiente para operador '{tok.valor}'")
                b = stack.pop()
                a = stack.pop()
                dest = self._alloc_dreg()
                self._emit_operator(tok.valor, dest, a, b)
                stack.append(dest)

            elif tok.tipo == TOKEN_KEYWORD and tok.valor == "RES":
                # RES é pra pegar o resultado anterior
                if not stack:
                    raise RuntimeError("Pilha vazia para RES")
                n_reg = stack.pop()
                self._emit(f"    VCVT.S32.F64 S0, {n_reg}")
                self._emit(f"    VMOV R0, S0")
                self._emit(f"    LDR R1, =result_table")
                self._emit(f"    LDR R2, =result_count")
                self._emit(f"    LDR R2, [R2]")
                self._emit(f"    SUB R2, R2, #1")
                self._emit(f"    SUB R2, R2, R0")
                self._emit(f"    LSL R2, R2, #3")  
                self._emit(f"    ADD R1, R1, R2")
                dreg = self._alloc_dreg()
                self._emit(f"    VLDR {dreg}, [R1]")
                stack.append(dreg)

            elif tok.tipo == TOKEN_IDENTIFIER:
                # Identificador pode ser variável
                name = tok.valor
                self._ensure_mem_var(name)
                if stack:
                    # Atribuição: salva o valor da pilha na variável
                    val_reg = stack[-1]  
                    self._emit(f"    LDR R0, =var_{name}")
                    self._emit(f"    VSTR {val_reg}, [R0]")
                else:
                    # Leitura: carrega da variável pra pilha
                    dreg = self._alloc_dreg()
                    self._emit(f"    LDR R0, =var_{name}")
                    self._emit(f"    VLDR {dreg}, [R0]")
                    stack.append(dreg)

        # Salva resultado da linha na tabela de resultados
        if stack:
            result_reg = stack[-1]
            idx = self.num_results
            self._ensure_result_slot(idx)
            self._emit(f"    LDR R0, =result_{idx}")
            self._emit(f"    VSTR {result_reg}, [R0]")
            self._emit(f"    LDR R0, =result_table")
            off = idx * 8
            if off > 0:
                self._emit(f"    ADD R0, R0, #{off}")
            self._emit(f"    VSTR {result_reg}, [R0]")
            self._emit(f"    LDR R0, =result_count")
            self._emit(f"    LDR R1, [R0]")
            self._emit(f"    ADD R1, R1, #1")
            self._emit(f"    STR R1, [R0]")
            self.num_results += 1

    def _emit_operator(self, op, dest, a, b):
        # Emite instruções pro operador específico
        # Usa instruções VFP pra operações em double
        if op == '+':
            self._emit(f"    VADD.F64 {dest}, {a}, {b}")
        elif op == '-':
            self._emit(f"    VSUB.F64 {dest}, {a}, {b}")
        elif op == '*':
            self._emit(f"    VMUL.F64 {dest}, {a}, {b}")
        elif op == '/':
            self._emit(f"    VDIV.F64 {dest}, {a}, {b}")
        elif op == '//':
            # Divisão inteira: trunc(a / b)
            self._emit(f"    VDIV.F64 {dest}, {a}, {b}")
            self._emit(f"    VCVT.S32.F64 S0, {dest}")
            self._emit(f"    VCVT.F64.S32 {dest}, S0")
        elif op == '%':
            # Resto: a - trunc(a/b) * b
            tmp = self._alloc_dreg()
            self._emit(f"    VDIV.F64 {tmp}, {a}, {b}")
            self._emit(f"    VCVT.S32.F64 S0, {tmp}")
            self._emit(f"    VCVT.F64.S32 {tmp}, S0")
            self._emit(f"    VMUL.F64 {tmp}, {tmp}, {b}")
            self._emit(f"    VSUB.F64 {dest}, {a}, {tmp}")
        elif op == '^':
            # Potenciação: B é inteiro positivo
            # Loop pra multiplicar A por ele mesmo B vezes
            lbl = _next_label()
            self._emit(f"    VCVT.S32.F64 S0, {b}")
            self._emit(f"    VMOV R2, S0")
            # dest = 1.0
            one_lbl = f"one_{lbl}"
            self.data.append(f"{one_lbl}: .word 0x00000000, 0x3FF00000")
            self._emit(f"    LDR R0, ={one_lbl}")
            self._emit(f"    VLDR {dest}, [R0]")
            self._emit_label(f"pow_loop_{lbl}")
            self._emit(f"    CMP R2, #0")
            self._emit(f"    BLE pow_end_{lbl}")
            self._emit(f"    VMUL.F64 {dest}, {dest}, {a}")
            self._emit(f"    SUB R2, R2, #1")
            self._emit(f"    B pow_loop_{lbl}")
            self._emit_label(f"pow_end_{lbl}")

    def generate_full(self, all_line_tokens):
        # Gera o assembly completo para todas as linhas
        # Junta tudo: código, dados, etc.
        global _label_id
        _label_id = 0
        self.code = []
        self.data = []
        self.data_labels = {}
        self.mem_vars = set()
        self.num_results = 0
        self.vfp_sp = 0

        for i, tokens in enumerate(all_line_tokens):
            self._emit(f"    @ --- Linha {i + 1} ---")
            self.process_line(tokens)

        # Monta arquivo completo
        lines = []
        lines.append(".global _start")
        lines.append(".text")
        lines.append("_start:")
        lines.extend(self.code)
        lines.append("halt:")
        lines.append("    B halt")
        lines.append("")
        lines.append(".data")
        lines.append(".align 3")
        max_results = max(self.num_results, 1)
        lines.append(f"result_table: .space {max_results * 8}")
        lines.append("result_count: .word 0")
        for d in self.data:
            lines.append(d)
        return "\n".join(lines) + "\n"
