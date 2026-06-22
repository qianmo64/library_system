# ui/reader_window.py

from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from service.reader_service import *


class ReaderWindow:

    def __init__(self, root):

        self.root = root

        self.create_widgets()

        self.load_readers()

    def create_widgets(self):

        top_frame = Frame(self.root)

        top_frame.pack(
            fill=X,
            pady=10
        )

        Button(
            top_frame,
            text="添加读者",
            command=self.add_reader
        ).pack(
            side=RIGHT,
            padx=5
        )

        Button(
            top_frame,
            text="修改读者",
            command=self.update_reader
        ).pack(
            side=RIGHT,
            padx=5
        )

        Button(
            top_frame,
            text="删除读者",
            command=self.delete_reader
        ).pack(
            side=RIGHT,
            padx=5
        )

        Button(
            top_frame,
            text="刷新",
            command=self.load_readers
        ).pack(
            side=LEFT,
            padx=5
        )

        columns = (
            "编号",
            "姓名",
            "性别",
            "电话",
            "地址",
            "注册日期"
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

    def load_readers(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        readers = get_readers()

        for row in readers:

            self.tree.insert(
                "",
                END,
                values=row
            )

    def add_reader(self):

        self.open_edit_window()

    def update_reader(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "提示",
                "请选择读者"
            )
            return

        data = self.tree.item(
            selected[0]
        )["values"]

        self.open_edit_window(data)

    def delete_reader(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "提示",
                "请选择读者"
            )
            return

        reader_id = self.tree.item(
            selected[0]
        )["values"][0]

        result = messagebox.askyesno(
            "确认",
            "确定删除吗？"
        )

        if not result:
            return

        success, msg = remove_reader(
            reader_id
        )

        if success:

            messagebox.showinfo(
                "成功",
                msg
            )

            self.load_readers()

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

        win.title("读者信息")

        labels = [
            "姓名",
            "性别",
            "电话",
            "地址"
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

        def save():

            if data:

                success, msg = modify_reader(
                    data[0],
                    entries[0].get(),
                    entries[1].get(),
                    entries[2].get(),
                    entries[3].get()
                )

            else:

                success, msg = add_new_reader(
                    entries[0].get(),
                    entries[1].get(),
                    entries[2].get(),
                    entries[3].get()
                )

            if success:

                messagebox.showinfo(
                    "成功",
                    msg
                )

                win.destroy()

                self.load_readers()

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
            row=5,
            column=0,
            columnspan=2,
            pady=10
        )