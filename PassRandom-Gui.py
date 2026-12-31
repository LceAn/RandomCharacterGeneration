from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from password_generator import generate_password, generate_phrase, load_words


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

        self.exclude = tk.StringVar()
        self.word_count = tk.StringVar(value="8")
        self.separator = tk.StringVar(value="-")
        self.word_status = tk.StringVar(value="每行一个词，至少 256 个不同的词")
        self.words = ()
        self.mode = ttk.Notebook(root)
        self.mode.grid(row=0, columnspan=3, padx=16, pady=(16, 10), sticky="ew")
        chars = ttk.Frame(self.mode, padding=12)
        phrases = ttk.Frame(self.mode, padding=12)
        self.mode.add(chars, text="随机字符")
        self.mode.add(phrases, text="本地词表短语")

        def entry(frame, row, label, var):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=5)
            ttk.Entry(frame, textvariable=var, width=20).grid(row=row, column=1, padx=8)

        entry(chars, 0, "长度", self.length)
        entry(chars, 1, "额外排除", self.exclude)
        for index, (label, flag) in enumerate([
            ("包含大写字母", self.include_uppercase), ("包含特殊字符", self.include_symbols),
            ("包含数字", self.include_digits), ("排除易混字符 0 O 1 l I", self.exclude_ambiguous),
        ], start=2):
            ttk.Checkbutton(chars, text=label, variable=flag).grid(
                row=index, columnspan=2, pady=3, sticky="w")
        ttk.Button(phrases, text="打开 UTF-8 词表", command=self._choose_words).grid(
            row=0, columnspan=2, sticky="ew")
        ttk.Label(phrases, textvariable=self.word_status).grid(row=1, columnspan=2, pady=8)
        entry(phrases, 2, "词数", self.word_count)
        entry(phrases, 3, "分隔符", self.separator)
        ttk.Label(phrases, text="只在本机读取。空行和重复词会自动忽略。").grid(
            row=4, columnspan=2, pady=4)
        ttk.Entry(root, textvariable=self.password, width=44, state="readonly").grid(
            row=1, columnspan=3, padx=16, pady=8)
        for col, (label, command) in enumerate([
            ("生成", self._generate), ("复制", self._copy), ("清空结果", self._clear),
        ]):
            ttk.Button(root, text=label, command=command).grid(row=2, column=col, pady=(4, 14))
        self.mode.bind("<<NotebookTabChanged>>", self._clear)
        for variable in (self.length, self.include_uppercase, self.include_digits,
                         self.include_symbols, self.exclude_ambiguous, self.exclude,
                         self.word_count, self.separator):
            variable.trace_add("write", self._clear)

    def _clear(self, *_args) -> None:
        self.password.set("")

    def _choose_words(self) -> None:
        path = filedialog.askopenfilename(title="选择本地词表")
        if not path:
            return
        self._clear()
        self.words = ()
        self.word_status.set("尚未加载有效词表")
        try:
            self.words = load_words(path)
            self.word_status.set(f"已加载 {len(self.words)} 个不同的词")
        except (OSError, ValueError) as exc:
            messagebox.showerror("词表错误", str(exc))

    def _generate(self) -> None:
        self._clear()
        try:
            if self.mode.index("current") == 1:
                if not self.words:
                    raise ValueError("请先加载本地词表")
                result = generate_phrase(self.words, int(self.word_count.get()), self.separator.get())
            else:
                length = int(self.length.get())
                if length > 4096:
                    raise ValueError("界面最多生成 4096 个字符")
                result = generate_password(
                    length,
                    include_uppercase=self.include_uppercase.get(),
                    include_symbols=self.include_symbols.get(),
                    include_digits=self.include_digits.get(),
                    exclude_ambiguous=self.exclude_ambiguous.get(),
                    exclude=self.exclude.get(),
                )
            self.password.set(result)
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
