import tkinter as tk
from tkinter import messagebox


class TextUtilityApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Day 03 - Text Utility")
        self.root.geometry("540x400")

        self.text_box = tk.Text(root, font=("Consolas", 11), height=12, wrap="word")
        self.text_box.pack(fill="both", expand=True, padx=14, pady=(14, 8))
        self.text_box.bind("<<Modified>>", self.on_text_change)

        self.stats_var = tk.StringVar(value="Words: 0 | Characters: 0 | Lines: 0")
        tk.Label(root, textvariable=self.stats_var, font=("Segoe UI", 10, "bold")).pack(
            anchor="w", padx=14, pady=(0, 8)
        )

        row = tk.Frame(root)
        row.pack(fill="x", padx=14, pady=(0, 14))

        tk.Button(row, text="UPPER", command=lambda: self.transform("upper"), width=9).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(row, text="lower", command=lambda: self.transform("lower"), width=9).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(row, text="Title", command=lambda: self.transform("title"), width=9).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(row, text="Copy", command=self.copy_text, width=9).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(row, text="Reset", command=self.reset_all, width=9).pack(side="right")

    def on_text_change(self, _event=None):
        content = self.text_box.get("1.0", "end-1c")
        words = len(content.split()) if content.strip() else 0
        chars = len(content)
        lines = len(content.splitlines()) if content else 0
        self.stats_var.set(f"Words: {words} | Characters: {chars} | Lines: {lines}")
        self.text_box.edit_modified(False)

    def transform(self, mode: str):
        content = self.text_box.get("1.0", "end-1c")
        if mode == "upper":
            updated = content.upper()
        elif mode == "lower":
            updated = content.lower()
        else:
            updated = content.title()

        self.text_box.delete("1.0", tk.END)
        self.text_box.insert("1.0", updated)
        self.on_text_change()

    def copy_text(self):
        content = self.text_box.get("1.0", "end-1c")
        if not content:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        messagebox.showinfo("Copied", "Text copied to clipboard.")

    def reset_all(self):
        self.text_box.delete("1.0", tk.END)
        self.on_text_change()


if __name__ == "__main__":
    root = tk.Tk()
    TextUtilityApp(root)
    root.mainloop()
