import json
import os
from typing import Any

USERS_FILE = "data/users.json"
HISTORY_FILE = "data/history.json"


def load_users() -> dict[str, Any]:
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_users(users: Any) -> None:
    folder = os.path.dirname(USERS_FILE)
    if folder:
        if not os.path.exists(folder):
            os.mkdir(folder)
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)


def load_history() -> list[dict[str, Any]]:
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if type(data) is list:
                return data
            return []
    except Exception:
        return []


def save_history(history: list[dict[str, Any]]) -> None:
    folder = os.path.dirname(HISTORY_FILE)
    if folder:
        if not os.path.exists(folder):
            os.mkdir(folder)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)


def save_review_to_history(username: str, review_text: str) -> None:
    clean_user = username.strip()
    if not clean_user:
        clean_user = "anonymous"
    history = load_history()
    entry = {
        "user": clean_user,
        "review": review_text
    }
    history.append(entry)
    save_history(history)


def register_user(login: str, password: str) -> tuple[bool, str]:
    login = login.strip()
    if not login or not password:
        return False, "Заполните логин и пароль"

    users = load_users()
    if login in users:
        return False, "Такой логин уже занят"

    users[login] = {"password": password}
    save_users(users)
    return True, "Регистрация выполнена"


def authenticate_user(login: str, password: str) -> tuple[bool, str, bool]:
    login = login.strip()
    if not login or not password:
        return False, "Заполните логин и пароль", False

    users = load_users()
    user = users.get(login)
    if not user:
        return False, "Пользователь не найден", False
    if user.get("password") != password:
        return False, "Неверный пароль", False

    is_admin = bool(user.get("isAdmin", False))
    return True, "Вход выполнен", is_admin