# ui/record_window.py

from tkinter import *
from tkinter import ttk

from service.borrow_service import *


class RecordWindow:

    def __init__(self, root):

        self.root = root

        self.create_widgets()

        self.load_records()

    def create_widgets(self):

        top_frame = Frame(self.root)

        top_frame.pack(
            fill=X,
            pady=10
        )

        Button(
            top_frame,
            text="全部记录",
            command=self.load_records
        ).pack(
            side=LEFT,
            padx=5
        )

        Button(
            top_frame,
            text="未归还记录",
            command=self.load_unreturned
        ).pack(
            side=LEFT,
            padx=5
        )

        columns = (
            "借阅ID",
            "读者姓名",
            "图书名称",
            "借阅日期",
            "归还日期",
            "状态"
        )

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
            )

            self.tree.column(
                col,
                width=150,
                anchor=CENTER
            )

        self.tree.pack(
            fill=BOTH,
            expand=True
        )

    def clear_tree(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

    def load_records(self):

        self.clear_tree()

        records = get_records()

        for row in records:

            self.tree.insert(
                "",
                END,
                values=row
            )

    def load_unreturned(self):

        self.clear_tree()

        records = get_unreturned()

        for row in records:

            self.tree.insert(
                "",
                END,
                values=row
            )