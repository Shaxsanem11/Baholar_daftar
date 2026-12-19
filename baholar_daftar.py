# Fanlar ro'yxati
fanlar = ["Ingliz tili", "Tarix", "Biologiya"]

# O'quvchilar ro'yxati
oquvchilar = [
    {"ism": "Bekzod", "baholar": {"Tarix": 4}},
    {"ism": "Madina", "baholar": {"Ingliz tili": 5}},
]

menyu = """1. O'quvchilar
2. O'quvchi qo'shish
3. Baho qo'yish
4. Baholarni ko'rish
5. Chiqish"""
def oquvchilar_royxati():
    """O'quvchilar ro'yxati"""
    for i, oquvchi in enumerate(oquvchilar, 1):
        print(i, oquvchi["ism"])
def yangi_oquvchi():
    ism = input("O'quvchi ismi: ")

    for oquvchi in oquvchilar:
        if oquvchi["ism"] == ism:
            print("Bu o'quvchi bor")
            return

    oquvchilar.append({"ism": ism, "baholar": {}})
    print("O'quvchi qo'shildi!")
def baholash():
    ism = input("O'quvchi ismi: ")

    for oquvchi in oquvchilar:
        if oquvchi["ism"] == ism:
            fan = input("Fan nomi: ")

            if fan not in fanlar:
                print("Bunday fan yo'q")
                return

            baho = int(input("Baho (2-5): "))

            if baho < 2 or baho > 5:
                print("Baho noto'g'ri")
                return

            oquvchi["baholar"][fan] = baho
            print("Baho qo'yildi!")
            return

    print("Bunday o'quvchi yo'q")
def baholar_royxati():
    ism = input("O'quvchi ismi: ")

    for oquvchi in oquvchilar:
        if oquvchi["ism"] == ism:
            if not oquvchi["baholar"]:
                print("Hali baho yo'q")
                return

            for fan, baho in oquvchi["baholar"].items():
                print(fan, ":", baho)
            return

    print("Bunday o'quvchi yo'q")
def main():
    while True:
        print(menyu)
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            oquvchilar_royxati()

        elif tanlov == "2":
            yangi_oquvchi()

        elif tanlov == "3":
            baholash()

        elif tanlov == "4":
            baholar_royxati()

        elif tanlov == "5":
            print("Xayr!")
            break

        else:
            print("Bunday amal yo'q")


main()

