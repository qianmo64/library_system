# ui/login_window.py

from tkinter import *
from tkinter import messagebox

from service.auth_service import user_login
from ui.main_window import MainWindow


class LoginWindow:

    def __init__(self, root):

        self.root = root

        self.root.title("图书管理系统登录")

        self.root.geometry("400x250")

        Label(
            root,
            text="图书管理系统",
            font=("微软雅黑", 18)
        ).pack(pady=20)

        frame = Frame(root)
        frame.pack()

        Label(
            frame,
            text="用户名"
        ).grid(row=0, column=0, pady=10)

        self.username_entry = Entry(frame)

        self.username_entry.grid(
            row=0,
            column=1
        )

        Label(
            frame,
            text="密码"
        ).grid(row=1, column=0)

        self.password_entry = Entry(
            frame,
            show="*"
        )

        self.password_entry.grid(
            row=1,
            column=1
        )

        Button(
            root,
            text="登录",
            width=15,
            command=self.login
        ).pack(pady=20)

    def login(self):

        username = self.username_entry.get()

        password = self.password_entry.get()

        success, msg = user_login(
            username,
            password
        )

        if success:

            messagebox.showinfo(
                "提示",
                msg
            )

            self.root.destroy()

            new_root = Tk()

            MainWindow(new_root)

            new_root.mainloop()

        else:

            messagebox.showerror(
                "错误",
                msg
            )