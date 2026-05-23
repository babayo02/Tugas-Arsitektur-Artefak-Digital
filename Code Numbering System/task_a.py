def q1():
    Hexadecimal = "4A"
    decimal = int(Hexadecimal, 16)
    print("0x4F ke decimal =", decimal)

def q2():
    Hexadecimal = "4A"
    binary = format(int(Hexadecimal,16), '08b')
    print("0x4A ke binary =", binary)

def q3():
    decimal = 42
    binary = bin(decimal)[2:]
    print(decimal,"ke binary =", binary)

def q4():
    binary = "11010110"
    hexadecimal = format(int(binary,2),'X')
    hexadecimal1 = hex(int(binary,2))
    print(binary,"ke hexadecimal =", hexadecimal,"/", hexadecimal1)

def q5():
    binary = "11010110"
    decimal = int(binary,2)
    print("11010110 ke decimal =", decimal)

def q6():
    unsigned = int("FF",16)
    signed = unsigned - 256
    print("Unsigned int8:", unsigned)
    print("Signed int8:", signed)

def q7():
    U = 7
    G = 5
    O = 5
    print("Owner (7) =", format(U,'03b'))
    print("Group (5) =", format(G,'03b'))
    print("Other (5) =", format(O,'03b'))

def q8():
    decimal = 443
    hexadecimal = format(decimal,'X')
    hexadecimal1 = hex(decimal)
    print("443 ke hexadecimal =", hexadecimal,"/", hexadecimal1)

def q9():
    ip = [10,0,0,1]
    for octet in ip:
        print(format(octet,'02X'))

def q10():
    bytes_hex = "78 56 34 12"
    parts = bytes_hex.split()

    parts.reverse()
    corrected = ''.join(parts)
    decimal = int(corrected,16)

    print("Corrected:", ' '.join(parts))
    print("Hexadecimal:", "0x"+corrected)
    print("Decimal:", decimal)

while True:

    print("\n===== Pilih Menu =====")
    print("1. Q1")
    print("2. Q2")
    print("3. Q3")
    print("4. Q4")
    print("5. Q5")
    print("6. Q6")
    print("7. Q7")
    print("8. Q8")
    print("9. Q9")
    print("10. Q10")
    print("11. Tampilkan Semua")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("===== Q1 =====")
        q1()

    elif pilihan == "2":
        print("===== Q2 =====")
        q2()

    elif pilihan == "3":
        print("===== Q3 =====")
        q3()

    elif pilihan == "4":
        print("===== Q4 =====")
        q4()

    elif pilihan == "5":
        print("===== Q5 =====")
        q5()

    elif pilihan == "6":
        print("===== Q6 =====")
        q6()

    elif pilihan == "7":
        print("===== Q7 =====")
        q7()

    elif pilihan == "8":
        print("===== Q8 =====")
        q8()

    elif pilihan == "9":
        print("===== Q9 =====")
        q9()

    elif pilihan == "10":
        print("===== Q10 =====")
        q10()

    elif pilihan == "11":
        print("===== Q1 =====")
        q1()
        print("===== Q2 =====")
        q2()
        print("===== Q3 =====")
        q3()
        print("===== Q4 =====")
        q4()
        print("===== Q5 =====")
        q5()
        print("===== Q6 =====")
        q6()
        print("===== Q7 =====")
        q7()
        print("===== Q8 =====")
        q8()
        print("===== Q9 =====")
        q9()
        print("===== Q10 =====")
        q10()

    elif pilihan == "0":
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")