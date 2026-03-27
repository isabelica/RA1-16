.global _start
.text
_start:
    @ --- Linha 1 ---
    LDR R0, =const_0
    VLDR d0, [R0]
    LDR R0, =const_1
    VLDR d1, [R0]
    VADD.F64 d2, d0, d1
    LDR R0, =const_2
    VLDR d3, [R0]
    LDR R0, =const_3
    VLDR d4, [R0]
    VADD.F64 d5, d3, d4
    VMUL.F64 d6, d2, d5
    LDR R0, =result_0
    VSTR d6, [R0]
    LDR R0, =result_table
    VSTR d6, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 2 ---
    LDR R0, =const_4
    VLDR d0, [R0]
    LDR R0, =const_5
    VLDR d1, [R0]
    VDIV.F64 d2, d0, d1
    LDR R0, =const_6
    VLDR d3, [R0]
    LDR R0, =const_7
    VLDR d4, [R0]
    VSUB.F64 d5, d3, d4
    VMUL.F64 d6, d2, d5
    LDR R0, =result_1
    VSTR d6, [R0]
    LDR R0, =result_table
    ADD R0, R0, #8
    VSTR d6, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 3 ---
    LDR R0, =const_8
    VLDR d0, [R0]
    LDR R0, =const_9
    VLDR d1, [R0]
    VDIV.F64 d3, d0, d1
    VCVT.S32.F64 S0, d3
    VCVT.F64.S32 d3, S0
    VMUL.F64 d3, d3, d1
    VSUB.F64 d2, d0, d3
    LDR R0, =const_10
    VLDR d4, [R0]
    LDR R0, =const_11
    VLDR d5, [R0]
    VCVT.S32.F64 S0, d5
    VMOV R2, S0
    LDR R0, =one_12
    VLDR d6, [R0]
pow_loop_12:
    CMP R2, #0
    BLE pow_end_12
    VMUL.F64 d6, d6, d4
    SUB R2, R2, #1
    B pow_loop_12
pow_end_12:
    VADD.F64 d7, d2, d6
    LDR R0, =result_2
    VSTR d7, [R0]
    LDR R0, =result_table
    ADD R0, R0, #16
    VSTR d7, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 4 ---
    LDR R0, =const_13
    VLDR d0, [R0]
    LDR R0, =const_14
    VLDR d1, [R0]
    VMUL.F64 d2, d0, d1
    LDR R0, =const_15
    VLDR d3, [R0]
    LDR R0, =const_16
    VLDR d4, [R0]
    VADD.F64 d5, d3, d4
    VMUL.F64 d6, d2, d5
    LDR R0, =result_3
    VSTR d6, [R0]
    LDR R0, =result_table
    ADD R0, R0, #24
    VSTR d6, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 5 ---
    LDR R0, =const_17
    VLDR d0, [R0]
    LDR R0, =const_18
    VLDR d1, [R0]
    VDIV.F64 d2, d0, d1
    LDR R0, =const_19
    VLDR d3, [R0]
    LDR R0, =const_20
    VLDR d4, [R0]
    VCVT.S32.F64 S0, d4
    VMOV R2, S0
    LDR R0, =one_21
    VLDR d5, [R0]
pow_loop_21:
    CMP R2, #0
    BLE pow_end_21
    VMUL.F64 d5, d5, d3
    SUB R2, R2, #1
    B pow_loop_21
pow_end_21:
    VADD.F64 d6, d2, d5
    LDR R0, =result_4
    VSTR d6, [R0]
    LDR R0, =result_table
    ADD R0, R0, #32
    VSTR d6, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 6 ---
    LDR R0, =const_22
    VLDR d0, [R0]
    LDR R0, =const_23
    VLDR d1, [R0]
    VCVT.S32.F64 S0, d1
    VMOV R2, S0
    LDR R0, =one_24
    VLDR d2, [R0]
pow_loop_24:
    CMP R2, #0
    BLE pow_end_24
    VMUL.F64 d2, d2, d0
    SUB R2, R2, #1
    B pow_loop_24
pow_end_24:
    LDR R0, =const_25
    VLDR d3, [R0]
    LDR R0, =const_26
    VLDR d4, [R0]
    VSUB.F64 d5, d3, d4
    VMUL.F64 d6, d2, d5
    LDR R0, =result_5
    VSTR d6, [R0]
    LDR R0, =result_table
    ADD R0, R0, #40
    VSTR d6, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 7 ---
    LDR R0, =const_27
    VLDR d0, [R0]
    LDR R0, =var_MEM
    VSTR d0, [R0]
    LDR R0, =result_6
    VSTR d0, [R0]
    LDR R0, =result_table
    ADD R0, R0, #48
    VSTR d0, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 8 ---
    LDR R0, =var_MEM
    VLDR d0, [R0]
    LDR R0, =const_28
    VLDR d1, [R0]
    LDR R0, =const_29
    VLDR d2, [R0]
    VMUL.F64 d3, d1, d2
    VADD.F64 d4, d0, d3
    LDR R0, =result_7
    VSTR d4, [R0]
    LDR R0, =result_table
    ADD R0, R0, #56
    VSTR d4, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 9 ---
    LDR R0, =const_30
    VLDR d0, [R0]
    VCVT.S32.F64 S0, d0
    VMOV R0, S0
    LDR R1, =result_table
    LDR R2, =result_count
    LDR R2, [R2]
    SUB R2, R2, #1
    SUB R2, R2, R0
    LSL R2, R2, #3
    ADD R1, R1, R2
    VLDR d1, [R1]
    LDR R0, =result_8
    VSTR d1, [R0]
    LDR R0, =result_table
    ADD R0, R0, #64
    VSTR d1, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
    @ --- Linha 10 ---
    LDR R0, =const_31
    VLDR d0, [R0]
    VCVT.S32.F64 S0, d0
    VMOV R0, S0
    LDR R1, =result_table
    LDR R2, =result_count
    LDR R2, [R2]
    SUB R2, R2, #1
    SUB R2, R2, R0
    LSL R2, R2, #3
    ADD R1, R1, R2
    VLDR d1, [R1]
    LDR R0, =const_32
    VLDR d2, [R0]
    LDR R0, =const_33
    VLDR d3, [R0]
    VMUL.F64 d4, d2, d3
    VMUL.F64 d5, d1, d4
    LDR R0, =result_9
    VSTR d5, [R0]
    LDR R0, =result_table
    ADD R0, R0, #72
    VSTR d5, [R0]
    LDR R0, =result_count
    LDR R1, [R0]
    ADD R1, R1, #1
    STR R1, [R0]
halt:
    B halt

.data
.align 3
result_table: .space 80
result_count: .word 0
const_0: .word 0x00000000, 0x3FF00000
const_1: .word 0x00000000, 0x40000000
const_2: .word 0x00000000, 0x40080000
const_3: .word 0x00000000, 0x40100000
result_0: .double 0.0
const_4: .word 0x00000000, 0x40240000
const_5: .word 0x00000000, 0x40000000
const_6: .word 0x00000000, 0x40140000
const_7: .word 0x00000000, 0x3FF00000
result_1: .double 0.0
const_8: .word 0x00000000, 0x40180000
const_9: .word 0x00000000, 0x40080000
const_10: .word 0x00000000, 0x40000000
const_11: .word 0x00000000, 0x40000000
one_12: .word 0x00000000, 0x3FF00000
result_2: .double 0.0
const_13: .word 0x00000000, 0x40200000
const_14: .word 0x00000000, 0x40000000
const_15: .word 0x00000000, 0x40080000
const_16: .word 0x00000000, 0x40080000
result_3: .double 0.0
const_17: .word 0x00000000, 0x40220000
const_18: .word 0x00000000, 0x40080000
const_19: .word 0x00000000, 0x40100000
const_20: .word 0x00000000, 0x40000000
one_21: .word 0x00000000, 0x3FF00000
result_4: .double 0.0
const_22: .word 0x00000000, 0x40000000
const_23: .word 0x00000000, 0x40100000
one_24: .word 0x00000000, 0x3FF00000
const_25: .word 0x00000000, 0x40180000
const_26: .word 0x00000000, 0x40080000
result_5: .double 0.0
const_27: .word 0x00000000, 0x401C0000
var_MEM: .double 0.0
result_6: .double 0.0
const_28: .word 0x00000000, 0x40080000
const_29: .word 0x00000000, 0x40000000
result_7: .double 0.0
const_30: .word 0x00000000, 0x00000000
result_8: .double 0.0
const_31: .word 0x00000000, 0x3FF00000
const_32: .word 0x00000000, 0x40080000
const_33: .word 0x00000000, 0x40080000
result_9: .double 0.0
