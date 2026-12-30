from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from password_generator import generate_password


class PasswordGeneratorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("强密码生成器")
        root.resizable(False, False)

        self.length = tk.StringVar(value="16")
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)
        self.password = tk.StringVar()

        tk.Label(root, text="强密码生成器", font=("Arial", 16, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(20, 10)
        )
        tk.Label(root, text="长度：").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        tk.Entry(root, textvariable=self.length, width=10).grid(row=1, column=1, sticky="w", padx=10, pady=5)
        tk.Checkbutton(root, text="包含大写字母", variable=self.include_uppercase).grid(
            row=2, column=0, columnspan=2, padx=10, pady=5, sticky="w"
        )
        tk.Checkbutton(root, text="包含特殊字符", variable=self.include_symbols).grid(
            row=3, column=0, columnspan=2, padx=10, pady=5, sticky="w"
        )
        tk.Checkbutton(root, text="包含数字", variable=self.include_digits).grid(
            row=4, column=0, columnspan=2, padx=10, pady=5, sticky="w"
        )
        tk.Checkbutton(root, text="排除易混字符 0 O 1 l I", variable=self.exclude_ambiguous).grid(
            row=5, column=0, columnspan=2, padx=10, pady=5, sticky="w"
        )
        tk.Button(root, text="生成", command=self._generate).grid(row=6, column=0, pady=16)
        tk.Button(root, text="复制", command=self._copy).grid(row=6, column=1, pady=16)
        tk.Entry(root, textvariable=self.password, width=34, state="readonly").grid(
            row=7, column=0, columnspan=2, padx=10, pady=(0, 16)
        )

    def _generate(self) -> None:
        try:
            self.password.set(
                generate_password(
                    int(self.length.get()),
                    include_uppercase=self.include_uppercase.get(),
                    include_symbols=self.include_symbols.get(),
                    include_digits=self.include_digits.get(),
                    exclude_ambiguous=self.exclude_ambiguous.get(),
                )
            )
        except ValueError as exc:
            messagebox.showerror("参数错误", str(exc))

    def _copy(self) -> None:
        if not self.password.get():
            self._generate()
        if self.password.get():
            self.root.clipboard_clear()
            self.root.clipboard_append(self.password.get())
            self.root.update()


def main() -> None:
    root = tk.Tk()
    PasswordGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
