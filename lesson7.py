from db import get_connection, add_product, load_products, update_product, delete_product, init_db
init_db()

add_product("Молоко", 75.0, "Напитки", 10)
add_product("Хлеб", 40.0, "Выпечка", 25)
add_product("Яблоки", 120.0, "Фрукты", 15)

products = load_products()
print("Все продукты:")
for p in products:
    print(p)

update_product(1, "Молоко", 55.0, "Молочное", 40)
update_product(2, "Черный хлеб", 45.0, "Выпечка", 30)


print("\nПосле изменений:")
products = load_products()
for p in products:
    print(p)