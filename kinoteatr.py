# Kinoteatr biletleri kassasi
# Bul programma kinolardi korsetiw, bos orinlardi koriw ham bilet satiw ushin jaratilgan.

kinolar = [
    {"ati": "Robotlar shahri", "bahasi": 6, "bos_orinlar": [1, 2, 3, 4, 5, 6, 7, 8]},
    {"ati": "Qorli tog'", "bahasi": 4, "bos_orinlar": [1, 2, 3, 4, 5, 6, 7, 8]},
    {"ati": "Dengiz sirlari", "bahasi": 5, "bos_orinlar": [1, 2, 3, 4, 5, 6, 7, 8]}
]

menyu = """
========== KINOTEATR KASSASI ==========
1. Kinolar dizimi
2. Bos orinlar
3. Bilet aliw
4. Shigiw
=======================================
"""


def kinolar_dizimin_korsetiw():
    """Kinolardin atlarin ham bilet bahalarin korsetedi."""
    print("\n--- Kinolar dizimi ---")
    for kino in kinolar:
        print(f"{kino['ati']} — ${kino['bahasi']}")


def bos_orinlardi_korsetiw():
    """Tangalgan kinodagi bos orinlardi korsetedi."""
    ati = input("Kino atin kiritin: ").strip()

    for kino in kinolar:
        if kino["ati"].lower() == ati.lower():
            if kino["bos_orinlar"]:
                print(f"Bos orinlar: {kino['bos_orinlar']}")
            else:
                print("Bos orin joq.")
            return

    print("Bunday kino joq.")


def bilet_satiw_balansin_jańalaw(balans):
    """Kino ham orin tanlaydi, bilet satadi ham balansdi qaytaradi."""
    ati = input("Kino atin kiritin: ").strip()

    tandalgan_kino = None

    for kino in kinolar:
        if kino["ati"].lower() == ati.lower():
            tandalgan_kino = kino
            break

    if tandalgan_kino is None:
        print("Bunday kino joq.")
        return balans

    if not tandalgan_kino["bos_orinlar"]:
        print("Bos orin joq.")
        return balans

    try:
        orin = int(input(
            f"Bos orinlardan birin tanlan {tandalgan_kino['bos_orinlar']}: "
        ))
    except ValueError:
        print("Qate: orin nomerin san menen kiritin.")
        return balans

    if orin not in tandalgan_kino["bos_orinlar"]:
        print("Bul orin band yamasa duris emes.")
        return balans

    bahasi = tandalgan_kino["bahasi"]

    if balans < bahasi:
        print("Qarji jetkiliksiz.")
        return balans

    balans -= bahasi
    tandalgan_kino["bos_orinlar"].remove(orin)

    print("Bilet satip alindi!")
    print(f"Kino: {tandalgan_kino['ati']}")
    print(f"Orin: {orin}")
    print(f"Tolengen baha: ${bahasi}")

    return balans


def bas_dastur():
    """Menyu arqali kinoteatr kassasin basqaradi."""
    balans = 25

    while True:
        print(menyu)
        print(f"Qalgan qarji: ${balans}")

        tanlaw = input("Amaldi tanlan (1-4): ").strip()

        if tanlaw == "1":
            kinolar_dizimin_korsetiw()

        elif tanlaw == "2":
            bos_orinlardi_korsetiw()

        elif tanlaw == "3":
            balans = bilet_satiw_balansin_jańalaw(balans)

        elif tanlaw == "4":
            print("Xosh, aman bolin!")
            break

        else:
            print("Bunday amal joq. 1 den 4 ke shekem san kiritin.")


if name == "main":
    bas_dastur()
