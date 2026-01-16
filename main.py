import random

def bomb_game():
    print("🎮 Bombani top o‘yini")
    print("1 dan 9 gacha son tanlang. Bittasida bomba bor 💣")

    bomba = random.randint(1, 9)

    tanlov = int(input("Son kiriting (1-9): "))

    if tanlov == bomba:
        print("💥 Boom! Siz bombani topdingiz. Yutqazdingiz!")
    else:
        print("🎉 Tabriklaymiz! Siz tirik qoldingiz!")
        print("Bomba bu yerda edi:", bomba)

bomb_game()
