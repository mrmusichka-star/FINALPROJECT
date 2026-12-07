import tkinter as tk
from FinalProject.modules import UI_logic
from FinalProject.modules import data


def get_valid_reviews():
    history = data.load_history()
    valid_reviews = []
    if type(history) is list:
        for item in history:
            if type(item) is dict:
                user = item.get("user", "unknown")
                review = item.get("review", "")
                valid_reviews.append({
                    "user": user,
                    "review": review
                })
    return valid_reviews


def format_history_reviews():
    reviews = get_valid_reviews()
    if not reviews:
        return "Отзывов пока нет."

    lines = []
    number = 1
    for item in reviews:
        user = item.get("user", "unknown")
        review = item.get("review", "")
        lines.append(f"{number}. {user}: {review}")
        number += 1

    return "\n".join(lines)


def open_reviews_panel(app):
    if app.reviews_panel is not None:
        if app.reviews_panel.winfo_exists():
            app.reviews_panel.destroy()

    if app.is_admin:
        panel_height = 410
    else:
        panel_height = 390

    app.reviews_panel = tk.Frame(
        app.frame,
        width=480,
        height=panel_height,
        bg="#161A22",
        highlightbackground="#2B3242",
        highlightthickness=1
    )
    app.reviews_panel.place(relx=0.5, rely=0.5, anchor="center")
    app.reviews_panel.pack_propagate(False)

    close_btn = tk.Button(
        app.reviews_panel,
        text="×",
        bg="#161A22",
        fg="#94A3B8",
        activebackground="#262D3D",
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Consolas", 12, "bold"),
        command=app.reviews_panel.place_forget
    )
    close_btn.place(relx=1.0, rely=0.0, x=-10, y=6, anchor="ne")
    UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

    tk.Label(
        app.reviews_panel,
        text="Отзывы",
        fg="#38BDF8",
        bg="#161A22",
        font=("Consolas", 13, "bold")
    ).pack(pady=(16, 10))

    if app.is_admin:
        search_frame = tk.Frame(app.reviews_panel, bg="#161A22")
        search_frame.pack(padx=20, pady=(0, 8), fill="x")

        tk.Label(
            search_frame,
            text="Поиск:",
            fg="#94A3B8",
            bg="#161A22",
            font=("Arial", 10)
        ).pack(side="left", padx=(0, 6))

        search_entry = tk.Entry(
            search_frame,
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=("Arial", 10)
        )
        search_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 8))

        sort_descending = False

        def toggle_sort():
            nonlocal sort_descending
            sort_descending = not sort_descending
            if sort_descending:
                sort_btn.config(text="Сорт: Я → А")
            else:
                sort_btn.config(text="Сорт: А → Я")
            fill_listbox()

        sort_btn = tk.Button(
            search_frame,
            text="Сорт: А → Я",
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
            command=toggle_sort
        )
        sort_btn.pack(side="left")
        UI_logic.on_cursor(sort_btn, "#4C5773", "#333C52")

        reviews_listbox = tk.Listbox(
            app.reviews_panel,
            width=56,
            height=9,
            bg="#0F1115",
            fg="#E2E8F0",
            selectbackground="#0284C7",
            selectforeground="#FFFFFF",
            relief="flat",
            highlightthickness=0,
            font=("Consolas", 10)
        )
        reviews_listbox.pack(padx=20, pady=(0, 8))

        feedback_label = tk.Label(
            app.reviews_panel,
            text="",
            fg="#94A3B8",
            bg="#161A22",
            font=("Arial", 9),
            wraplength=420
        )
        feedback_label.pack(pady=(0, 8))

        all_reviews = []
        displayed_reviews = []

        def fill_listbox(event=None):
            nonlocal all_reviews, displayed_reviews
            reviews_listbox.delete(0, tk.END)
            all_reviews = get_valid_reviews()

            query = search_entry.get().strip().lower()
            filtered = []
            for item in all_reviews:
                username = str(item.get("user", "unknown")).lower()
                if not query or query in username:
                    filtered.append(item)

            displayed_reviews = sorted(
                filtered,
                key=lambda x: str(x.get("user", "unknown")).lower(),
                reverse=sort_descending
            )

            if not displayed_reviews:
                if query:
                    reviews_listbox.insert(tk.END, f"Пользователей по запросу «{query}» не найдено.")
                else:
                    reviews_listbox.insert(tk.END, "Отзывов пока нет.")
                return

            number = 1
            for item in displayed_reviews:
                user = item.get("user", "unknown")
                review = item.get("review", "")
                reviews_listbox.insert(tk.END, f"{number}. {user}: {review}")
                number += 1

        def refresh_reviews():
            search_entry.delete(0, tk.END)
            fill_listbox()
            feedback_label.config(text="Список обновлён", fg="#94A3B8")

        def delete_selected_review():
            if not displayed_reviews:
                feedback_label.config(text="Удалять нечего", fg="#F87171")
                return

            selected = reviews_listbox.curselection()
            if not selected:
                feedback_label.config(text="Выберите отзыв для удаления", fg="#F87171")
                return

            index = selected[0]
            if index < 0 or index >= len(displayed_reviews):
                feedback_label.config(text="Выберите отзыв для удаления", fg="#F87171")
                return

            target_item = displayed_reviews[index]
            updated_reviews = []
            removed = False
            for item in all_reviews:
                if not removed and item == target_item:
                    removed = True
                    continue
                updated_reviews.append(item)

            try:
                data.save_history(updated_reviews)
                fill_listbox()
                feedback_label.config(text="Отзыв удалён из history.json", fg="#4ADE80")
            except Exception as exc:
                feedback_label.config(text=f"Ошибка удаления: {exc}", fg="#F87171")

        fill_listbox()
        search_entry.bind("<KeyRelease>", fill_listbox)

        actions_frame = tk.Frame(app.reviews_panel, bg="#161A22")
        actions_frame.pack()

        delete_btn = tk.Button(
            actions_frame,
            text="Удалить",
            bg="#991B1B",
            fg="#FFFFFF",
            activebackground="#B91C1C",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=5,
            command=delete_selected_review
        )
        delete_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(delete_btn, "#DC2626", "#991B1B")

        refresh_btn = tk.Button(
            actions_frame,
            text="Обновить",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=5,
            command=refresh_reviews
        )
        refresh_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(refresh_btn, "#4C5773", "#333C52")
    else:
        reviews_listbox = tk.Listbox(
            app.reviews_panel,
            width=56,
            height=6,
            bg="#0F1115",
            fg="#E2E8F0",
            selectbackground="#0284C7",
            selectforeground="#FFFFFF",
            relief="flat",
            highlightthickness=0,
            font=("Consolas", 10)
        )
        reviews_listbox.pack(padx=20, pady=(0, 8))

        review_entry = tk.Entry(
            app.reviews_panel,
            width=48,
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=("Arial", 10)
        )
        review_entry.pack(pady=(2, 4), ipady=5)

        feedback_label = tk.Label(
            app.reviews_panel,
            text="",
            fg="#94A3B8",
            bg="#161A22",
            font=("Arial", 9),
            wraplength=420
        )
        feedback_label.pack(pady=(2, 6))

        current_reviews = []

        def fill_listbox():
            nonlocal current_reviews
            reviews_listbox.delete(0, tk.END)
            current_reviews = get_valid_reviews()

            if not current_reviews:
                reviews_listbox.insert(tk.END, "Отзывов пока нет.")
                return

            number = 1
            for item in current_reviews:
                user = item.get("user", "unknown")
                review = item.get("review", "")
                reviews_listbox.insert(tk.END, f"{number}. {user}: {review}")
                number += 1

        def on_select_review(event=None):
            if not current_reviews:
                return
            selected = reviews_listbox.curselection()
            if not selected:
                return
            index = selected[0]
            if index < 0 or index >= len(current_reviews):
                return

            item = current_reviews[index]
            if item.get("user") != app.login_val:
                feedback_label.config(text="Можно изменять только свой отзыв", fg="#F87171")
                return

            review_entry.delete(0, tk.END)
            review_entry.insert(0, item.get("review", ""))
            feedback_label.config(text="Отредактируйте текст и нажмите «Сохранить изменения»", fg="#94A3B8")

        def submit_review(event=None):
            text = review_entry.get().strip()
            if not text:
                feedback_label.config(text="Введите текст отзыва", fg="#F87171")
                return
            try:
                data.save_review_to_history(app.login_val, text)
                review_entry.delete(0, tk.END)
                fill_listbox()
                feedback_label.config(
                    text=f"Сохранено в history.json от имени {app.login_val}",
                    fg="#4ADE80"
                )
            except Exception as exc:
                feedback_label.config(text=f"Ошибка сохранения: {exc}", fg="#F87171")

        def save_edited_review():
            if not current_reviews:
                feedback_label.config(text="Нет отзывов для изменения", fg="#F87171")
                return

            selected = reviews_listbox.curselection()
            if not selected:
                feedback_label.config(text="Выберите отзыв в списке для изменения", fg="#F87171")
                return

            index = selected[0]
            if index < 0 or index >= len(current_reviews):
                feedback_label.config(text="Выберите отзыв в списке для изменения", fg="#F87171")
                return

            new_text = review_entry.get().strip()
            if not new_text:
                feedback_label.config(text="Текст отзыва не может быть пустым", fg="#F87171")
                return

            item = current_reviews[index]
            if item.get("user") != app.login_val:
                feedback_label.config(text="Можно изменять только свой отзыв", fg="#F87171")
                return

            updated_reviews = []
            current_index = 0
            for existing in current_reviews:
                if current_index == index:
                    updated_reviews.append({
                        "user": existing.get("user", app.login_val),
                        "review": new_text
                    })
                else:
                    updated_reviews.append(existing)
                current_index += 1

            try:
                data.save_history(updated_reviews)
                review_entry.delete(0, tk.END)
                fill_listbox()
                reviews_listbox.selection_set(index)
                feedback_label.config(text="Отзыв обновлён в history.json", fg="#4ADE80")
            except Exception as exc:
                feedback_label.config(text=f"Ошибка изменения: {exc}", fg="#F87171")

        fill_listbox()
        reviews_listbox.bind("<<ListboxSelect>>", on_select_review)
        review_entry.bind("<Return>", submit_review)

        actions_frame = tk.Frame(app.reviews_panel, bg="#161A22")
        actions_frame.pack()

        save_btn = tk.Button(
            actions_frame,
            text="Добавить новый",
            bg="#0284C7",
            fg="#FFFFFF",
            activebackground="#0369A1",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=5,
            command=submit_review
        )
        save_btn.pack(side="left", padx=5)
        UI_logic.on_cursor(save_btn, "#1F90CF", "#0369A1")

        edit_btn = tk.Button(
            actions_frame,
            text="Сохранить изменения",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=5,
            command=save_edited_review
        )
        edit_btn.pack(side="left", padx=5)
        UI_logic.on_cursor(edit_btn, "#4C5773", "#333C52")