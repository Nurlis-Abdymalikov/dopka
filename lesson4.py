class Book:
    def __init__(self, title, author, pages, format="бумажная"):
        self.title = title
        self.author = author
        self.pages = pages
        self.format = format


    def __str__(self):
        return f'"{self.title}" — {self.author}, {self.pages} стр.'

    def __len__(self):
        return self.pages

    def __add__(self, other):
        if isinstance(other, Book):
            return f"Вместе: {self.pages + other.pages} страниц"
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Book):
            return self.pages == other.pages
        return False

    def __getitem__(self, chapter):
        return f"Глава {chapter}: содержание книги '{self.title}'"

    @classmethod
    def from_string(cls, s: str):
        title, author, pages = s.split(", ")
        return cls(title, author, int(pages))

    @staticmethod
    def is_thick(pages: int) -> bool:
        return pages > 500


book1 = Book("1984,", "Дж. Оруэлл,", 328)
book2 = Book.from_string("Мастер и Маргарита, М. Булгаков, 480")
book3 = Book("Python", "Гвидо", 200)

book = "1984, Дж. Оруэлл, 400"
print(Book.from_string(book))
print(book1)
print(book2)
print(len(book1))
print(book1 + book2)
print(book1 == book2)
print(book1[5])
print(Book.is_thick(600))
print(Book.is_thick(300))
print(book3.format)