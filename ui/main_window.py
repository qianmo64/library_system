# ui/main_window.py

from tkinter import *
from tkinter import ttk

from ui.book_window import BookWindow
from ui.reader_window import ReaderWindow
from ui.borrow_window import BorrowWindow
from ui.record_window import RecordWindow


class MainWindow:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "图书管理系统"
        )

        self.root.geometry(
            "1200x700"
        )

        notebook = ttk.Notebook(root)

        notebook.pack(
            fill=BOTH,
            expand=True
        )

        book_frame = Frame(notebook)

        reader_frame = Frame(notebook)

        borrow_frame = Frame(notebook)

        record_frame = Frame(notebook)

        notebook.add(
            book_frame,
            text="图书管理"
        )

        notebook.add(
            reader_frame,
            text="读者管理"
        )

        notebook.add(
            borrow_frame,
            text="借阅管理"
        )

        notebook.add(
            record_frame,
            text="借阅记录"
        )

        BookWindow(book_frame)

        ReaderWindow(reader_frame)

        BorrowWindow(borrow_frame)

        RecordWindow(record_frame)