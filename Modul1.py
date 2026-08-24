# Del 1a: Det vanliga spelkortet (Card) – Du börjar enkelt med att skapa ett klassiskt spelkort som håller koll på färg och värde.
# Del 1b: Kampkortet (BattleCard) – Du tar sedan konceptet vidare och skapar ett stridskort i stil med Hearthstone eller Gwent med egen skada, liv och mana-kostnad.

# 1a

import os
import subprocess

subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

class Card():
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def get_card(self):
        return self.suit + " " + self.value


card1 = Card("Hjärter", "Ess")
card2 = Card("Spader", "Kung")
card3 = Card("Ruter", "Dam")
card4 = Card("Klöver", "10")

print(card1.get_card())
print(card2.get_card())
print(card3.get_card())
print(card4.get_card())