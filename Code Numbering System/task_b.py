from datetime import datetime

def b1():
    with open("mystery.bin", "rb") as f:
        data = f.read(4)

        print("Raw Bytes :", data)
        print("Hex Bytes :", data.hex(' ').upper())

        if data == bytes([0x50, 0x4B, 0x03, 0x04]):
            print("File Type : ZIP / Office Document")

        elif data == bytes([0x89, 0x50, 0x4E, 0x47]):
            print("File Type : PNG Image")

        elif data == bytes([0xFF, 0xD8, 0xFF, 0xE0]):
            print("File Type : JPEG Image")

        elif data == bytes([0x25, 0x50, 0x44, 0x46]):
            print("File Type : PDF Document")

        else:
            print("File Type : Unknown")

def b2():
        with open("mystery.bin","rb") as f:

                f.seek(0x10)
                data = f.read(4)

                raw_hex = data.hex(' ').upper()
                print("Raw bytes :", raw_hex)

                reversed_bytes = data[::-1]
                reversed_hex = reversed_bytes.hex(' ').upper()
                print("Reversed  :", reversed_hex)

                decimal_value = int.from_bytes(data, byteorder='little')
                print("Decimal   :", decimal_value)

                utc_date = datetime.utcfromtimestamp(decimal_value)
                print("UTC Date  :", utc_date)

def b3():
    with open("mystery.bin","rb") as f:

        f.seek(0x20)
        data = f.read(16)
        text = data.decode('utf-16le', errors='ignore')
        print("Raw bytes :", data.hex(' ').upper())
        print("Decoded UTF-16LE :", text)

def b4():
    with open("mystery.bin", "rb") as f:

        f.seek(0x30)
        data = f.read(4)

        print("Raw bytes :", data.hex(' ').upper())

        reversed_bytes = data[::-1]
        print("Reversed  :", reversed_bytes.hex(' ').upper())

        hex_value = reversed_bytes.hex().upper()
        print("Hex value :", "0x" + hex_value)

        decimal_value = int.from_bytes(data, byteorder='little')
        print("Decimal   :", decimal_value)

        # Common network services
        services = {
            20: "FTP Data Transfer",
            21: "FTP Control",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            67: "DHCP Server",
            68: "DHCP Client",
            69: "TFTP",
            80: "HTTP",
            110: "POP3",
            123: "NTP",
            143: "IMAP",
            161: "SNMP",
            179: "BGP",
            389: "LDAP",
            443: "HTTPS",
            445: "SMB",
            465: "SMTPS",
            514: "Syslog",
            587: "SMTP Submission",
            636: "LDAPS",
            993: "IMAPS",
            995: "POP3S",
            1433: "Microsoft SQL Server",
            1521: "Oracle Database",
            1723: "PPTP VPN",
            3306: "MySQL",
            3389: "Remote Desktop Protocol (RDP)",
            5432: "PostgreSQL",
            5900: "VNC",
            6379: "Redis",
            8080: "HTTP Alternate",
            8443: "HTTPS Alternate"
        }

        service = services.get(
            decimal_value,
            "Unknown / Not a standard port"
        )

        print("Service   :", service)

while True:
    print("\n===== Pilih Menu =====")
    print("1. B1")
    print("2. B2")
    print("3. B3")
    print("4. B4")
    print("5. Tampilkan Semua")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("===== B1 =====")
        b1()

    elif pilihan == "2":
        print("===== B2 =====")
        b2()

    elif pilihan == "3":
        print("===== B3 =====")
        b3()

    elif pilihan == "4":
        print("===== B4 =====")
        b4()

    elif pilihan == "5":
        print("===== B1 =====")
        b1()
        print("===== B2 =====")
        b2()
        print("===== B3 =====")
        b3()
        print("===== B4 =====")
        b4()

    elif pilihan == "0":
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")