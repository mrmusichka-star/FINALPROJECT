import tkinter as tk
from FinalProject.modules import data


def clear(*entries):
    for entry in entries:
        entry.delete(0, tk.END)


def register(login: str, password: str) -> tuple[bool, str]:
    return data.register_user(login, password)


def login(login: str, password: str) -> tuple[bool, str]:
    return data.authenticate_user(login, password)

def on_cursor(btn, hexcolor, default_hexcolor):
    if not (hexcolor.startswith("#") and default_hexcolor.startswith("#")):
        raise ValueError("Цвета должны быть в формате HEX и начинаться с '#'")

    btn.config(bg=default_hexcolor)
    btn.bind("<Enter>", lambda event: btn.config(bg=hexcolor))
    btn.bind("<Leave>", lambda event: btn.config(bg=default_hexcolor))