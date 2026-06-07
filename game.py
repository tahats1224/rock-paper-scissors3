import random

player_score = 0
computer_score = 0

choices = ["سنگ", "کاغذ", "قیچی"]

print("🎮 بازی سنگ، کاغذ، قیچی")
print("برای خروج بنویس: خروج")

while True:

    player = input("\nسنگ، کاغذ یا قیچی؟ ")

    if player == "خروج":
        break

    if player not in choices:
        print("❌ ورودی نامعتبر است!")
        continue

    computer = random.choice(choices)

    print("🤖 انتخاب کامپیوتر:", computer)

    if player == computer:
        print("➖ مساوی!")

    elif (
        (player == "سنگ" and computer == "قیچی") or
        (player == "کاغذ" and computer == "سنگ") or
        (player == "قیچی" and computer == "کاغذ")
    ):
        print("✅ تو بردی!")
        player_score += 1

    else:
        print("❌ کامپیوتر برد!")
        computer_score += 1

    print("\n📊 امتیازات:")
    print("👤 بازیکن:", player_score)
    print("🤖 کامپیوتر:", computer_score)

print("\n🏁 بازی تمام شد!")

print("📊 نتیجه نهایی:")
print("👤 بازیکن:", player_score)
print("🤖 کامپیوتر:", computer_score)

if player_score > computer_score:
    print("🏆 برنده نهایی: تو!")
elif computer_score > player_score:
    print("🏆 برنده نهایی: کامپیوتر!")
else:
    print("🤝 بازی مساوی شد!")
