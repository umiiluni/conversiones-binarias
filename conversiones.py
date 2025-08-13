
def bin_a_dec(b):
    return int(b, 2)

def dec_a_bin(d):
    return bin(d)[2:]

def dec_fracc_a_bin(num, bits=5):
    entero = int(num)
    fracc = num - entero
    bin_ent = bin(entero)[2:]
    bin_frac = ""
    for _ in range(bits):
        fracc *= 2
        bin_frac += str(int(fracc))
        fracc -= int(fracc)
    return f"{bin_ent}.{bin_frac}"

def comp1(b):
    return ''.join('1' if x == '0' else '0' for x in b)

def comp2(b):
    return bin(int(comp1(b), 2) + 1)[2:].zfill(len(b))


print("Binario '1011' -> Decimal:", bin_a_dec("1011"))
print("Decimal 11 -> Binario:", dec_a_bin(11))
print("Decimal 10.625 -> Binario:", dec_fracc_a_bin(10.625))
print("Complemento a 1 de 1010:", comp1("1010"))
print("Complemento a 2 de 1010:", comp2("1010"))
