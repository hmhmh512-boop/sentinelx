import tkinter as tk
from gui.app import SentinelGUI
from engines.context_engine import analyze_context
from engines.apk_engine import analyze_manifest
from engines.binary_engine import analyze_binary

def scan(path):
    res = []
    if path.endswith(".xml"):
        res += analyze_manifest(open(path,errors="ignore").read())
    elif path.endswith((".py",".js",".sh",".smali")):
        res += analyze_context(open(path,errors="ignore").read().splitlines())
    else:
        res += analyze_binary(open(path,"rb").read(200000))
    return res

root = tk.Tk()
SentinelGUI(root, scan)
root.mainloop()
