import random
import time
class Character:
    def __init__(self,name,health,attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    def attack(self,target):
        damage = random.randint(self.attack_power-4,self.attack_power+4)
        target.health -= damage
        print(f"{self.name} attacked {target.name} for {damage} damage")


print("🎮 RPG Savaş Simülatörüne Hoş Geldiniz! 🎮\n")
player = Character("Knight(You)",100,15)
monster = Character("Monster",80,20)

while player.health > 0 and monster.health > 0:

    choose = input("press 'x' to attack ")
    if choose == "x":
        player.attack(monster)
    else:
        print(f"{choose} is not a valid option,try again")
        continue

    if monster.health <= 0:
        print(f"Congratulations! You killed the {monster.name} ")
        break

    print(f"🤖 Now it is {monster.name}'s turn. Thinking...")
    time.sleep(1.5)

    monster.attack(player)

    if player.health <= 0:
        print("💀 You died! Game Over. 💀")
        break