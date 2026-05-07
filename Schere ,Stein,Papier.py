#basics
import random
hands=[
    """
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)
    """,
    """
        _______
    ---'   ____)____
              ______)
              _______)
             _______)
    ---.__________)
    """,
    """
        _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)
    """
]

rules='''
* Spielregeln: Schere, Stein, Papier
Es ist ganz einfach! Beide Spieler wählen gleichzeitig eines der drei Symbole.

Wer gewinnt:
Stein schlägt Schere: Stein gewinnt! 🪨 > ✂️
Schere schneidet Papier: Schere gewinnt! ✂️ > 📄
Papier schlägt Stein: Papier gewinnt! 📄 > 🪨

Was passiert bei einem Unentschieden?
Haben beide das Gleiche gewählt, wird einfach noch einmal gespielt!
---
'''


print("\n" + " ✨ STEIN • PAPIER • SCHERE ✨ ".center(40, "="))
print("Willkommen zur ultimativen Herausforderung!".center(40))
print("=" * 40)


user = input('\n➔ Drücke Enter zum Starten oder (help) für die Regeln: ')
if user.lower() == 'help':
    print(f'\n{rules}')

print("-" * 40)
 
choice = input('🕹️  Deine Wahl (Rock, Paper, Scissors): ').lower()
print("-" * 40)

computer = random.choice(hands)

#work
if choice == 'rock':
    print('\n[ DEINE WAHL ]' + hands[0])
elif choice == 'paper':
    print('\n[ DEINE WAHL ]' + hands[1])
elif choice == 'scissors' or choice == 'sissor':
    print('\n[ DEINE WAHL ]' + hands[2])
else:
    print('\n⚠️ Ungültige Wahl!')

print('[ COMPUTER WAHL ]' + computer)


print(" " + " ERGEBNIS ".center(38, "•"))


if choice == 'rock' and computer == hands[2] or choice == 'sissor'   and computer == hands[1] or choice == 'paper' and computer == hands[0]:
    print("\n" + " 🎉 GEWONNEN! DU BIST DER CHAMPION! 🎉 ".center(40))


elif choice == 'rock' and computer == hands[0] or   choice == 'scissors' and computer == hands[2] or choice == 'paper' and computer == hands[1]:
    print("\n" + " 🤝 UNENTSCHIEDEN! 🤝 ".center(40))


else:
    print("\n" + " 💀 VERLOREN! DER COMPUTER WAR KLÜGER 💀 ".center(40))

print("\n" + "=" * 40 + "\n")