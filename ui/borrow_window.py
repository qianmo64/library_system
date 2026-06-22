# ui/borrow_window.py

from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from service.borrow_service import *


class BorrowWindow:

    def __init__(self, root):

        self.root = root

        self.create_widgets()

    def create_widgets(self):

        top_frame = Frame(self.root)

        top_frame.pack(
            fill=X,
            pady=10
        )

        Label(
            top_frame,
            text="读者ID"
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        self.reader_entry = Entry(
            top_frame,
            width=15
        )

        self.reader_entry.grid(
            row=0,
            column=1
        )

        Label(
            top_frame,
            text="图书ID"
        ).grid(
            row=0,
            column=2,
            padx=5
        )

        self.book_entry = Entry(
            top_frame,
            width=15
        )

        self.book_entry.grid(
            row=0,
            column=3
        )

        Button(
            top_frame,
            text="借书",
            command=self.borrow_book
        ).grid(
            row=0,
            column=4,
            padx=10
        )

        Label(
            top_frame,
            text="借阅记录ID"
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=10
        )

        self.borrow_id_entry = Entry(
            top_frame,
            width=15
        )

        self.borrow_id_entry.grid(
            row=1,
            column=1
        )

        Label(
            top_frame,
            text="图书ID"
        ).grid(
            row=1,
            column=2,
            padx=5
        )

        self.return_book_entry = Entry(
            top_frame,
            width=15
        )

        self.return_book_entry.grid(
            row=1,
            column=3
        )

        Button(
            top_frame,
            text="还书",
            command=self.return_book
        ).grid(
            row=1,
            column=4,
            padx=10
        )

        self.result_label = Label(
            self.root,
            text="请输入借阅信息",
            fg="blue"
        )

        self.result_label.pack(
            pady=20
        )

    def borrow_book(self):

        reader_id = self.reader_entry.get()

        book_id = self.book_entry.get()

        if not reader_id or not book_id:

            messagebox.showwarning(
                "提示",
                "请输入读者ID和图书ID"
            )

            return

        try:

            reader_id = int(reader_id)

            book_id = int(book_id)

        except:

            messagebox.showerror(
                "错误",
                "ID必须为数字"
            )

            return

        success, msg = borrow_book(
            reader_id,
            book_id
        )

        if success:

            self.result_label.config(
                text=msg
            )

            messagebox.showinfo(
                "成功",
                msg
            )

        else:

            messagebox.showerror(
                "失败",
                msg
            )

    def return_book(self):

        borrow_id = self.borrow_id_entry.get()

        book_id = self.return_book_entry.get()

        if not borrow_id or not book_id:

            messagebox.showwarning(
                "提示",
                "请输入借阅记录ID和图书ID"
            )

            return

        try:

            borrow_id = int(borrow_id)

            book_id = int(book_id)

        except:

            messagebox.showerror(
                "错误",
                "ID必须为数字"
            )

            return

        success, msg = return_book_service(
            borrow_id,
            book_id
        )

        if success:

            self.result_label.config(
                text=msg
            )

            messagebox.showinfo(
                "成功",
                msg
            )

        else:

            messagebox.showerror(
                "失败",
                msg
            )