# model/borrow.py

class Borrow:

    def __init__(
            self,
            borrow_id=None,
            reader_id=None,
            book_id=None,
            borrow_date=None,
            return_date=None,
            status=""
    ):

        self.borrow_id = borrow_id

        self.reader_id = reader_id

        self.book_id = book_id

        self.borrow_date = borrow_date

        self.return_date = return_date

        self.status = status

    def __str__(self):

        return (
            f"Borrow("
            f"{self.borrow_id},"
            f"{self.reader_id},"
            f"{self.book_id}"
            f")"
        )