# ui/book_window.py

from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from service.book_service import *


class BookWindow:

    def __init__(self, root):

        self.root = root

        self.create_widgets()

        self.load_books()

    def create_widgets(self):

        top_frame = Frame(self.root)

        top_frame.pack(fill=X, pady=10)

        Label(
            top_frame,
            text="书名"
        ).pack(side=LEFT)

        self.search_entry = Entry(
            top_frame,
            width=20
        )

        self.search_entry.pack(
            side=LEFT,
            padx=5
        )

        Button(
            top_frame,
            text="查询",
            command=self.search_book
        ).pack(side=LEFT)

        Button(
            top_frame,
            text="刷新",
            command=self.load_books
        ).pack(
            side=LEFT,
            padx=5
        )

        Button(
            top_frame,
            text="删除图书",
            command=self.delete_book
        ).pack(
            side=RIGHT,
            padx=5
        )

        Button(
            top_frame,
            text="修改图书",
            command=self.update_book
        ).pack(
            side=RIGHT,
            padx=5
        )

        Button(
            top_frame,
            text="添加图书",
            command=self.add_book
        ).pack(
            side=RIGHT,
            padx=5
        )

        columns = (
            "编号",
            "书名",
            "作者",
            "出版社",
            "出版日期",
            "价格",
            "库存",
            "分类"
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
                width=120,
                anchor=CENTER
            )

        self.tree.pack(
            fill=BOTH,
            expand=True
        )

    def load_books(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        books = get_books()

        for book in books:

            self.tree.insert(
                "",
                END,
                values=book
            )

    def search_book(self):

        keyword = self.search_entry.get()

        for item in self.tree.get_children():

            self.tree.delete(item)

        books = search_books(keyword)

        for book in books:

            self.tree.insert(
                "",
                END,
                values=book
            )

    def add_book(self):

        self.open_edit_window()

    def update_book(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "提示",
                "请选择图书"
            )
            return

        values = self.tree.item(
            selected[0]
        )["values"]

        self.open_edit_window(values)

    def delete_book(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "提示",
                "请选择图书"
            )
            return

        book_id = self.tree.item(
            selected[0]
        )["values"][0]

        result = messagebox.askyesno(
            "确认",
            "确定删除吗？"
        )

        if not result:
            return

        success, msg = remove_book(book_id)

        if success:

            messagebox.showinfo(
                "成功",
                msg
            )

            self.load_books()

        else:

            messagebox.showerror(
                "失败",
                msg
            )

    def open_edit_window(
            self,
            data=None
    ):

        win = Toplevel()

        win.title("图书信息")

        labels = [
            "书名",
            "作者",
            "出版社",
            "出版日期",
            "价格",
            "库存",
            "分类ID"
        ]

        entries = []

        for i, text in enumerate(labels):

            Label(
                win,
                text=text
            ).grid(
                row=i,
                column=0,
                pady=5
            )

            e = Entry(win)

            e.grid(
                row=i,
                column=1
            )

            entries.append(e)

        if data:

            entries[0].insert(0, data[1])
            entries[1].insert(0, data[2])
            entries[2].insert(0, data[3])
            entries[3].insert(0, data[4])
            entries[4].insert(0, data[5])
            entries[5].insert(0, data[6])
            entries[6].insert(0, data[7])

        def save():

            if data:

                success, msg = modify_book(
                    data[0],
                    entries[0].get(),
                    entries[1].get(),
                    entries[2].get(),
                    entries[3].get(),
                    entries[4].get(),
                    entries[5].get()
                )

            else:

                success, msg = add_new_book(
                    entries[0].get(),
                    entries[1].get(),
                    entries[2].get(),
                    entries[3].get(),
                    entries[4].get(),
                    entries[5].get(),
                    entries[6].get()
                )

            if success:

                messagebox.showinfo(
                    "成功",
                    msg
                )

                win.destroy()

                self.load_books()

            else:

                messagebox.showerror(
                    "失败",
                    msg
                )

        Button(
            win,
            text="保存",
            command=save
        ).grid(
            row=8,
            column=0,
            columnspan=2,
            pady=10
        )