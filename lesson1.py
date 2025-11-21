class GameCharacter:
    def __init__(self, name, level, health):
        self.name = name
        self.level = level
        self.health = health

    def info(self):
        return f"Персонаж: {self.name}, Уровень: {self.level}, Здоровье: {self.health}"

    def level_up(self):
        self.level += 1
        print(f"{self.name} повысил уровень! Теперь уровень: {self.level}")


person1 = GameCharacter("Геральт", 25, 100)
person2 = GameCharacter("Леший", 15, 80)

print(person1.info())
print(person2.info())

person1.level_up()
person2.level_up()

print(person1.info())
print(person2.info())