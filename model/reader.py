# model/reader.py

class Reader:

    def __init__(
            self,
            reader_id=None,
            reader_name="",
            gender="",
            phone="",
            address="",
            register_date=None
    ):

        self.reader_id = reader_id

        self.reader_name = reader_name

        self.gender = gender

        self.phone = phone

        self.address = address

        self.register_date = register_date

    def __str__(self):

        return (
            f"Reader("
            f"{self.reader_id},"
            f"{self.reader_name}"
            f")"
        )