# model/book.py

class Book:

    def __init__(
            self,
            book_id=None,
            book_name="",
            author="",
            publisher="",
            publish_date=None,
            price=0.0,
            stock=0,
            category_id=None
    ):

        self.book_id = book_id

        self.book_name = book_name

        self.author = author

        self.publisher = publisher

        self.publish_date = publish_date

        self.price = price

        self.stock = stock

        self.category_id = category_id

    def __str__(self):

        return (
            f"Book("
            f"{self.book_id},"
            f"{self.book_name},"
            f"{self.author}"
            f")"
        )