import tkinter as tk
from FinalProject import main


def make_app():
    root = tk.Tk()
    app = main.IRS_Registration(root=root)
    return root, app


def test_initial_state_and_mode_switch():
    root, app = make_app()
    try:
        assert app.mode == "register"
        assert app.is_admin is False
        assert app.register_btn.cget("text") == "Регистрация"
        assert app.confirm_entry.winfo_manager() == "pack"

        app.switch_mode("login")
        assert app.mode == "login"
        assert app.root.title() == "IRS© — Community Login"
        assert app.register_btn.cget("text") == "Войти"
        assert app.confirm_entry.winfo_manager() == ""

        app.switch_mode("register")
        assert app.mode == "register"
        assert app.confirm_entry.winfo_manager() == "pack"
    finally:
        root.destroy()


def test_empty_login_validation():
    root, app = make_app()
    try:
        app.login_entry.delete(0, tk.END)
        app.handle_submit()
        assert app.status_label.cget("text") == "Введите логин"
        assert app.status_label.cget("fg") == "#F87171"
    finally:
        root.destroy()


def test_short_and_mismatched_password_validation():
    root, app = make_app()
    try:
        app.switch_mode("register")
        app.login_entry.insert(0, "test_user")
        app.password_entry.insert(0, "12345")
        app.confirm_entry.insert(0, "12345")
        app.handle_submit()
        assert app.status_label.cget("text") == "Пароль должен быть не меньше 8 символов"

        app.password_entry.delete(0, tk.END)
        app.confirm_entry.delete(0, tk.END)
        app.password_entry.insert(0, "secret123")
        app.confirm_entry.insert(0, "secret999")
        app.handle_submit()
        assert app.status_label.cget("text") == "Пароли не совпадают"
    finally:
        root.destroy()


def test_delete_user_panel_requires_admin():
    root, app = make_app()
    try:
        app.is_admin = False
        app.open_delete_user_panel()
        assert app.delete_user_panel is None

        app.is_admin = True
        app.open_delete_user_panel()
        assert app.delete_user_panel is not None
        assert app.delete_user_panel.winfo_exists()
    finally:
        root.destroy()