import random
from abc import ABC, abstractmethod

#1. BankAccount
class BankAccount:
    def __init__(self, name, balance, password):
        self.name = name
        self._balance = balance
        self.__password = password

    def deposit(self, amount, password):
        if password != self.__password:
            return "Неверный пароль!"
        self._balance += amount
        return self._balance

    def withdraw(self, amount, password):
        if password != self.__password:
            return "Неверный пароль!"
        if amount > self._balance:
            return "Недостаточно средств!"
        self._balance -= amount
        return self._balance

    def get_balance(self, password):
        if password != self.__password:
            return "Неверный пароль!"
        return self._balance

    def change_password(self, old_password, new_password):
        if old_password != self.__password:
            return "Старый пароль неверный"
        self.__password = new_password
        return "Пароль изменён"

    def __generate_pin(self):
        return f"{random.randint(0, 9999):04d}"

    def reset_pin(self, password):
        if password != self.__password:
            return "Неверный пароль!"
        new_pin = self.__generate_pin()
        self.__password = new_pin
        return new_pin


#2. NotificationSender
class NotificationSender(ABC):
    @abstractmethod
    def send(self, message, recipient):
        pass

    def get_service(self):
        return f"Сервис: {self._service}"


class EmailSender(NotificationSender):
    def __init__(self):
        self._service = "Gmail"

    def send(self, message, recipient):
        return f"Email sent to {recipient}"


class SmsSender(NotificationSender):
    def __init__(self):
        self._service = "Twilio"

    def send(self, message, recipient):
        return f"SMS sent to {recipient}"


class PushSender(NotificationSender):
    def __init__(self):
        self._service = "Firebase"

    def send(self, message, recipient):
        return f"Push sent to {recipient}"


# 3. UserAuth
class UserAuth:
    def __init__(self, username, account: BankAccount, notifier: NotificationSender):
        self.username = username
        self.account = account
        self.notifier = notifier

    def login(self, password):
        balance = self.account.get_balance(password)
        if isinstance(balance, int):
            print(self.notifier.send(f"Успешный вход: {self.username}", "system"))
            return True
        return False

    def transfer(self, amount, password, recipient_account: BankAccount):
        result = self.account.withdraw(amount, password)
        if not isinstance(result, int):
            return "Ошибка перевода"

        # Снимаем деньги и переводим
        recipient_account._balance += amount

        print(self.notifier.send(f"Перевод {amount} отправлен", "system"))
        print(self.notifier.send(f"Получено {amount} от {self.username}", "system"))
        return f"Перевод успешен. Новый баланс: {self.account._balance}"


if __name__ == "__main__":
    print("Тест BankAccount")
    john = BankAccount("John", 200, "123qwerty")
    print(john.deposit(50, "123qwerty"))              # 250
    print(john.withdraw(100, "123qwerty"))             # 150
    print(john.get_balance("123qwerty"))              # 150
    print(john.change_password("wrong", "new"))       # Старый пароль неверный
    print(john.change_password("123qwerty", "newpass"))  # Пароль изменён
    new_pin = john.reset_pin("newpass")
    print(new_pin)                                    # например 7291
    print(john.get_balance(new_pin))                  # 150

    print("\nТест NotificationSender")
    email = EmailSender()
    print(email.send("Привет", "test@gmail.com"))
    print(email.get_service())
    emaill = SmsSender()
    print(emaill.send("HIII", "test2@gmail.com"))
    print(SmsSender().get_service())

    print("\nТест UserAuth")
    john = BankAccount("John", 200, "secret")
    alice = BankAccount("Alice", 50, "pass123")
    notifier = SmsSender()

    auth = UserAuth("john_doe", john, notifier)

    auth.login("secret")  # → SMS sent to system

    print(auth.transfer(120, "secret", alice))
    print(f"John balance: {john._balance}")
    print(f"Alice balance: {alice._balance}")