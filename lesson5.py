class User:
    def __init__(self, name, is_admin=False):
        self.name = name
        self.is_admin = is_admin


def admin_only(func):
    def wrapper(user: User, *args, **kwargs):
        if not user.is_admin:
            print(PermissionError("Доступ запрещён! Только админ может выполнить эту операцию."))
        return func(user, *args, **kwargs)
    return wrapper


@admin_only
def delete_database(user: User):
    print("База данных удалена!")


@admin_only
def restart_server(user: User):
    print("Сервер перезагружен!")


admin = User("Алексей", is_admin=True)
user = User("Мария", is_admin=False)

delete_database(admin)
restart_server(admin)

try:
    delete_database(user)   # Ошибка
except PermissionError as i:
    print(i)