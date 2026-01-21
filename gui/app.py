import tkinter as tk
from tkinter import filedialog, ttk

class SentinelGUI:
    def __init__(self, root, scan_callback):
        root.title("SentinelX v100")
        root.geometry("1100x700")

        self.scan_callback = scan_callback

        tk.Button(root, text="Select File", command=self.pick).pack(pady=5)
        tk.Button(root, text="Scan", command=self.scan).pack(pady=5)

        self.table = ttk.Treeview(root, columns=("type","risk","detail"), show="headings")
        for c in ("type","risk","detail"):
            self.table.heading(c, text=c.upper())
        self.table.pack(expand=True, fill=tk.BOTH)

        self.target = None

    def pick(self):
        self.target = filedialog.askopenfilename()

    def scan(self):
        if not self.target:
            return
        for r in self.scan_callback(self.target):
            self.table.insert("", tk.END, values=r)
