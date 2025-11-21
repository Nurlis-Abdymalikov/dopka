"""
 ДЗ 6 вариант 1: Внешняя библиотека emoji

Название библиотеки: emoji
Версия: 2.14.0
Для чего нужна: превращает текстовые эмодзи вроде :smile: в настоящие значки

Реальные применения:
- Боты в Telegram / Discord
- Красивый вывод в консоли

Почему нельзя без неё?
с ней намного удобнее и красивее
"""

import emoji

def print_colored_status(text: str, icon: str, bold: bool = False):
    style = "\033[1m" if bold else ""
    reset = "\033[0m"
    print(emoji.emojize(f"{style}{icon} {text}{reset}"))


print_colored_status("Ракета", ":rocket:")
print_colored_status("Ноутбук", ":laptop:")
print_colored_status("Верно", ":check_mark_button:", bold=True)
print_colored_status("Неверно ", ":cross_mark:", bold=True)


