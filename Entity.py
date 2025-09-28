class Entity:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        print(f"Создан персонаж: {self.name} [Здоровье: {self.health}, Атака: {self.attack_power}]")

    def is_alive(self):
        return self.health > 0

    def show_status(self):
        print(f"[{self.name}] Здоровье: {self.health}")

    def attack(self, target):
        if self.is_alive():
            print(f"⚔️  {self.name} атакует {target.name}!")
            damage = self.attack_power
            target.take_damage(damage)
        else:
            print(f"{self.name} не может атаковать, так как он повержен.")

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"💔 {self.name} получает {damage} урона. Осталось здоровья: {self.health}")
        if not self.is_alive():
            print(f"☠️  {self.name} повержен!")