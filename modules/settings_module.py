import os
import tkinter as tk
from FinalProject.modules import UI_logic


BG_IMAGES = {
    "Фон 2": "bg2.png",
    "Фон 3": "bg3.png",
    "Фон 4": "bg4.png"
}

FONTS = [
    "New Times",
    "Consolas",
    "Verdana"
]


def get_images_dir(app):
    if app.images_dir:
        return app.images_dir
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "images")


def update_widget_font(widget, font_name):
    if "font" not in widget.keys():
        return

    current = widget.cget("font")
    if isinstance(current, tuple) and len(current) >= 2:
        widget.config(font=(font_name, *current[1:]))


def apply_font_recursive(parent, font_name):
    widgets = list(parent.winfo_children())
    for widget in widgets:
        widgets.extend(widget.winfo_children())
        update_widget_font(widget, font_name)


def ensure_bg_label(app):
    app.bg_label.lower()


def apply_background_image(app, filename):
    img_path = os.path.join(get_images_dir(app), filename)
    if not os.path.exists(img_path):
        return False, f"Файл не найден: {filename}"

    try:
        photo = tk.PhotoImage(file=img_path)
    except tk.TclError as exc:
        return False, f"Ошибка загрузки {filename}: {exc}"

    app.bg_cache[filename] = photo
    app.bg_image = photo
    app.bg_label.config(image=photo)
    ensure_bg_label(app)
    return True, f"Фон изменён: {filename}"


def apply_font(app, font_name):
    app.font_family = font_name
    apply_font_recursive(app.frame, font_name)


def open_settings_panel(app):
    if app.settings_panel is not None and app.settings_panel.winfo_exists():
        app.settings_panel.place(relx=0.5, rely=0.5, anchor="center")
        app.settings_panel.lift()
        return

    app.settings_panel = tk.Frame(
        app.frame,
        width=420,
        height=260,
        bg="#161A22",
        highlightbackground="#2B3242",
        highlightthickness=1
    )
    app.settings_panel.place(relx=0.5, rely=0.5, anchor="center")
    app.settings_panel.pack_propagate(False)

    close_btn = tk.Button(
        app.settings_panel,
        text="×",
        bg="#161A22",
        fg="#94A3B8",
        activebackground="#262D3D",
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Consolas", 12, "bold"),
        command=app.settings_panel.place_forget
    )
    close_btn.place(relx=1.0, rely=0.0, x=-10, y=6, anchor="ne")
    UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

    tk.Label(
        app.settings_panel,
        text="Настройки",
        fg="#38BDF8",
        bg="#161A22",
        font=("Consolas", 13, "bold")
    ).pack(pady=(14, 10))

    status_label = tk.Label(
        app.settings_panel,
        text="",
        fg="#94A3B8",
        bg="#161A22",
        font=("Arial", 9)
    )

    tk.Label(
        app.settings_panel,
        text="Фон:",
        fg="#D6DCE5",
        bg="#161A22",
        font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=30)

    bg_frame = tk.Frame(app.settings_panel, bg="#161A22")
    bg_frame.pack(fill="x", padx=30, pady=(4, 12))

    def select_bg(title_name):
        ok, message = apply_background_image(app, BG_IMAGES[title_name])
        status_label.config(text=message, fg="#4ADE80" if ok else "#F87171")

    for title_name in BG_IMAGES:
        btn = tk.Button(
            bg_frame,
            text=title_name,
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 9, "bold"),
            padx=10,
            pady=4,
            command=lambda name=title_name: select_bg(name)
        )
        btn.pack(side="left", padx=(0, 6))
        UI_logic.on_cursor(btn, "#4C5773", "#333C52")

    tk.Label(
        app.settings_panel,
        text="Шрифт:",
        fg="#D6DCE5",
        bg="#161A22",
        font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=30)

    font_frame = tk.Frame(app.settings_panel, bg="#161A22")
    font_frame.pack(fill="x", padx=30, pady=(4, 10))

    def select_font(font_name):
        apply_font(app, font_name)
        status_label.config(text=f"Шрифт: {font_name}", fg="#4ADE80")

    for font_name in FONTS:
        btn = tk.Button(
            font_frame,
            text=font_name,
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 9, "bold"),
            padx=10,
            pady=4,
            command=lambda name=font_name: select_font(name)
        )
        btn.pack(side="left", padx=(0, 6))
        UI_logic.on_cursor(btn, "#4C5773", "#333C52")

    status_label.pack(pady=(2, 0))