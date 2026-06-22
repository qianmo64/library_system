# model/admin.py

class Admin:

    def __init__(
            self,
            admin_id=None,
            username="",
            password=""
    ):

        self.admin_id = admin_id
        self.username = username
        self.password = password

    def __str__(self):

        return f"Admin({self.admin_id},{self.username})"