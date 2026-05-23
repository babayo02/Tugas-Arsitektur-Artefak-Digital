key = 0xAA
MAGIC_SIGNATURES = {
    bytes([0x7F, 0x45, 0x4C, 0x46]): "ELF (Linux executable)",
    bytes([0x4D, 0x5A]): "PE/EXE (Windows executable)",
    bytes([0xFF, 0xD8, 0xFF]): "JPEG image",
    bytes([0x89, 0x50, 0x4E, 0x47]): "PNG image",
    bytes([0x25, 0x50, 0x44, 0x46]): "PDF document",
    bytes([0x50, 0x4B, 0x03, 0x04]): "ZIP / Office document",}

def c2():

    with open("obfuscated_payload.bin", "rb") as f:

        # baca XOR key
        key = f.read(1)[0]

        # baca 8 byte encoded payload
        data = f.read(8)

    print("XOR Key:")
    print(f"{key:02X}")
    print()

    print("Encoded bytes:")
    print(data.hex(' ').upper())
    print()

    print("Manual XOR Decode:")

    decoded_bytes = []

    for i, byte in enumerate(data):

        decoded = byte ^ key
        decoded_bytes.append(decoded)

        print(f"Offset 0x{i+1:02X}")
        print(f"Encoded Byte : {byte:02X}")
        print(f"XOR Key      : {key:02X}")
        print(f"Decoded Byte : {decoded:02X}")
        print()

    print("First 4 decoded bytes:")
    print(' '.join(f"{b:02X}" for b in decoded_bytes[:4]))
    print()

    # convert ke ASCII
    ascii_result = ""

    for b in decoded_bytes[:4]:

        if 32 <= b <= 126:
            ascii_result += chr(b)
        else:
            ascii_result += "."

    print("ASCII:")
    print(ascii_result)



def c3():

    # buka file binary
    with open("obfuscated_payload.bin", "rb") as f:
        data = f.read()

    # ambil XOR key
    key = data[0]

    # ambil encoded payload
    encoded_payload = data[1:]

    # XOR decode
    decoded = bytes(b ^ key for b in encoded_payload)

    # tampilkan key
    print("===== C3 =====")
    print(f"Key : 0x{key:02X} ({key} decimal)")
    print()

    # tampilkan 4 byte pertama
    print("First 4 decoded bytes:")
    print(' '.join(f'{b:02X}' for b in decoded[:4]))
    print()

    # identifikasi file
    file_type = "Unknown"

    for signature, name in MAGIC_SIGNATURES.items():

        if decoded.startswith(signature):
            file_type = name
            break

    print("Identified file type:")
    print(file_type)
    print()
    with open("decoded_payload.bin", "wb") as f:
        f.write(decoded)

    print("Decoded payload saved as decoded_payload.bin")
    print()
    print("Verification Proof:")

    for i in range(len(encoded_payload)):

        assert decoded[i] ^ key == encoded_payload[i]

    print("Verification successful.")
    print("decoded_byte XOR key = encoded_byte")
while True:
    print("\n===== Pilih Menu =====")
    print("1. C2")
    print("2. C3")
    print("3. Tampilkan Semua")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("===== C1 =====")
        c2()

    elif pilihan == "2":
        print("===== C2 =====")
        c3()

    elif pilihan == "4":
        print("===== C2 =====")
        c2()
        print("===== C3 =====")
        c3()

    elif pilihan == "0":
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")