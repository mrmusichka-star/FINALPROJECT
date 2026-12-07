import os
import tkinter as tk
from FinalProject.modules.loader import init_logo
from FinalProject.modules import UI_logic
from FinalProject.modules import reviews_module
from FinalProject.modules import ai
from FinalProject.modules import data
from FinalProject.modules import settings_module


class IRS_Registration:

    def __init__(self, root=None):
        if root is not None:
            self.root = root
        else:
            self.root = tk.Tk()
        self.width = 1080
        self.height = 540
        self.root.resizable(False, False)
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.title("IRS© — Community Registration")
        self.mode = "register"
        self.is_admin = False
        self.whitelist = []
        self.login_val = ""
        self.menu_panel = None
        self.reviews_panel = None
        self.ai_panel = None
        self.delete_user_panel = None
        self.settings_panel = None
        self.bg_label = None
        self.bg_color = "#0F1115"
        self.font_family = "Arial"
        self.profile_photo = None

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.images_dir = os.path.join(base_dir, "images")
        icon_path = os.path.join(self.images_dir, "IRS.ico")
        bg_path = os.path.join(self.images_dir, "BG.png")
        self.user_path = os.path.join(self.images_dir, "user.png")
        self.admin_path = os.path.join(self.images_dir, "admin.png")

        if os.path.exists(icon_path):
            try:
                self.root.iconbitmap(icon_path)
            except tk.TclError:
                pass

        self.frame = tk.Frame(self.root, width=self.width, height=self.height, bg=self.bg_color)
        self.frame.pack(fill="both", expand=True)
        self.whitelist.append(self.frame)

        self.bg_image = None
        if os.path.exists(bg_path):
            try:
                self.bg_image = tk.PhotoImage(file=bg_path)
                self.bg_label = tk.Label(self.frame, image=self.bg_image, bg=self.bg_color, borderwidth=0)
                self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                self.whitelist.append(self.bg_label)
            except tk.TclError:
                pass

        self.build_auth_ui()

    def build_auth_ui(self):
        self.is_admin = False
        self.profile_panel = None
        self.menu_panel = None
        self.reviews_panel = None
        self.ai_panel = None
        self.delete_user_panel = None
        self.settings_panel = None

        self.selection_frame = tk.Frame(
            self.frame,
            width=420,
            height=34,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.selection_frame.place(relx=0.5, y=22, anchor="n")
        self.selection_frame.pack_propagate(False)

        self.login_selection = tk.Button(
            self.selection_frame,
            text="Вход",
            bg="#161A22",
            fg="#94A3B8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            command=lambda: self.switch_mode("login")
        )
        self.login_selection.pack(side="left", fill="both", expand=True)

        self.reg_selection = tk.Button(
            self.selection_frame,
            text="Регистрация",
            bg="#0284C7",
            fg="#FFFFFF",
            activebackground="#0369A1",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            command=lambda: self.switch_mode("register")
        )
        self.reg_selection.pack(side="left", fill="both", expand=True)

        self.card = tk.Frame(
            self.frame,
            width=420,
            height=420,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.card.place(relx=0.5, rely=0.53, anchor="center")
        self.card.pack_propagate(False)

        self.logo_label = tk.Label(
            self.card,
            text="IRS",
            fg="#38BDF8",
            bg="#161A22",
            font=("Consolas", 28, "bold")
        )
        self.logo_label.pack(pady=(16, 2))

        self.subtitle_label = tk.Label(
            self.card,
            text="COMMUNITY ACCESS",
            fg="#8B95A5",
            bg="#161A22",
            font=("Consolas", 9, "bold")
        )
        self.subtitle_label.pack(pady=(0, 8))

        self.login_label = tk.Label(
            self.card,
            text="Логин",
            fg="#D6DCE5",
            bg="#161A22",
            font=(self.font_family, 10)
        )
        self.login_label.pack(anchor="w", padx=55)

        self.login_entry = tk.Entry(
            self.card,
            width=34,
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=(self.font_family, 10)
        )
        self.login_entry.pack(pady=6)

        self.password_label = tk.Label(
            self.card,
            text="Пароль",
            fg="#D6DCE5",
            bg="#161A22",
            font=(self.font_family, 10)
        )
        self.password_label.pack(anchor="w", padx=55)

        self.password_entry = tk.Entry(
            self.card,
            width=34,
            show="*",
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=(self.font_family, 10)
        )
        self.password_entry.pack(pady=6)

        self.confirm_label = tk.Label(
            self.card,
            text="Повторите пароль",
            fg="#D6DCE5",
            bg="#161A22",
            font=(self.font_family, 10)
        )
        self.confirm_label.pack(anchor="w", padx=55)

        self.confirm_entry = tk.Entry(
            self.card,
            width=34,
            show="*",
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=(self.font_family, 10)
        )
        self.confirm_entry.pack(pady=6)

        self.status_label = tk.Label(
            self.card,
            text="",
            fg="#94A3B8",
            bg="#161A22",
            font=(self.font_family, 9)
        )
        self.status_label.pack(pady=4)

        self.btn_frame = tk.Frame(self.card, bg="#161A22")
        self.btn_frame.pack()

        self.register_btn = tk.Button(
            self.btn_frame,
            text="Регистрация",
            width=16,
            bg="#0284C7",
            fg="#FFFFFF",
            activebackground="#0369A1",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            command=self.handle_submit
        )
        self.register_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(self.register_btn, "#1F90CF", "#0369A1")

        self.clear_btn = tk.Button(
            self.btn_frame,
            text="Очистить",
            width=12,
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            font=(self.font_family, 10),
            command=self.handle_clear
        )
        self.clear_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(self.clear_btn, "#4C5773", "#333C52")

    def back_to_the_registration_frame(self):
        self.profile_photo = None
        for child in self.frame.winfo_children():
            if child not in self.whitelist:
                child.destroy()

        self.build_auth_ui()
        self.switch_mode("register")

    def handle_clear(self):
        UI_logic.clear(self.confirm_entry, self.password_entry, self.login_entry)
        self.status_label.config(text="", fg="#94A3B8")

    def open_delete_user_panel(self):
        if not self.is_admin:
            return

        if self.delete_user_panel is not None:
            if self.delete_user_panel.winfo_exists():
                self.delete_user_panel.destroy()

        self.delete_user_panel = tk.Frame(
            self.frame,
            width=440,
            height=320,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.delete_user_panel.place(relx=0.5, rely=0.5, anchor="center")
        self.delete_user_panel.pack_propagate(False)

        close_btn = tk.Button(
            self.delete_user_panel,
            text="×",
            bg="#161A22",
            fg="#94A3B8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 12, "bold"),
            command=self.delete_user_panel.place_forget
        )
        close_btn.place(relx=1.0, rely=0.0, x=-10, y=6, anchor="ne")
        UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

        tk.Label(
            self.delete_user_panel,
            text="Удаление пользователя",
            fg="#38BDF8",
            bg="#161A22",
            font=("Consolas", 13, "bold")
        ).pack(pady=(14, 10))

        users_listbox = tk.Listbox(
            self.delete_user_panel,
            width=48,
            height=9,
            bg="#0F1115",
            fg="#E2E8F0",
            selectbackground="#0284C7",
            selectforeground="#FFFFFF",
            relief="flat",
            highlightthickness=0,
            font=("Consolas", 10)
        )
        users_listbox.pack(padx=20, pady=(0, 8))

        status_label = tk.Label(
            self.delete_user_panel,
            text="",
            fg="#94A3B8",
            bg="#161A22",
            font=("Arial", 9)
        )
        status_label.pack(pady=(0, 8))

        current_logins = []

        def fill_users():
            nonlocal current_logins
            users_listbox.delete(0, tk.END)
            current_logins = []

            users_dict = data.load_users()
            if type(users_dict) is dict:
                number = 1
                for username in users_dict:
                    if username != self.login_val:
                        current_logins.append(username)
                        users_listbox.insert(tk.END, f"{number}. {username}")
                        number += 1

            if not current_logins:
                users_listbox.insert(tk.END, "Нет пользователей для удаления.")

        def remove_selected_user():
            if not current_logins:
                status_label.config(text="Удалять нечего", fg="#F87171")
                return

            selected = users_listbox.curselection()
            if not selected:
                status_label.config(text="Выберите пользователя", fg="#F87171")
                return

            idx = selected[0]
            if idx < 0:
                status_label.config(text="Выберите пользователя", fg="#F87171")
                return
            if idx >= len(current_logins):
                status_label.config(text="Выберите пользователя", fg="#F87171")
                return

            target_login = current_logins[idx]
            users_dict = data.load_users()
            if type(users_dict) is not dict:
                status_label.config(text="Ошибка загрузки users.json", fg="#F87171")
                return

            if target_login not in users_dict:
                status_label.config(text="Пользователь уже удалён", fg="#F87171")
                fill_users()
                return

            del users_dict[target_login]
            try:
                data.save_users(users_dict)
                fill_users()
                status_label.config(text=f"Пользователь {target_login} удалён", fg="#4ADE80")
            except Exception as exc:
                status_label.config(text=f"Ошибка удаления: {exc}", fg="#F87171")

        fill_users()

        btn_frame = tk.Frame(self.delete_user_panel, bg="#161A22")
        btn_frame.pack()

        del_btn = tk.Button(
            btn_frame,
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
            command=remove_selected_user
        )
        del_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(del_btn, "#DC2626", "#991B1B")

        refresh_btn = tk.Button(
            btn_frame,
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
            command=fill_users
        )
        refresh_btn.pack(side="left", padx=6)
        UI_logic.on_cursor(refresh_btn, "#4C5773", "#333C52")

    def open_ai_panel(self):
        if self.ai_panel is not None:
            if self.ai_panel.winfo_exists():
                self.ai_panel.place(relx=0.5, rely=0.5, anchor="center")
                self.ai_panel.lift()
                return

        self.ai_panel = tk.Frame(
            self.frame,
            width=520,
            height=340,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.ai_panel.place(relx=0.5, rely=0.5, anchor="center")
        self.ai_panel.pack_propagate(False)

        close_btn = tk.Button(
            self.ai_panel,
            text="×",
            bg="#161A22",
            fg="#94A3B8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 12, "bold"),
            command=self.ai_panel.place_forget
        )
        close_btn.place(relx=1.0, rely=0.0, x=-10, y=6, anchor="ne")
        UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

        tk.Label(
            self.ai_panel,
            text="ИИ-помощник",
            fg="#38BDF8",
            bg="#161A22",
            font=("Consolas", 13, "bold")
        ).pack(pady=(14, 8))

        prompt_entry = tk.Entry(
            self.ai_panel,
            width=48,
            bg="#0F1115",
            fg="#FFFFFF",
            insertbackground="#38BDF8",
            relief="flat",
            font=(self.font_family, 10)
        )
        prompt_entry.pack(pady=(0, 10), ipady=5)

        answer_frame = tk.Frame(self.ai_panel, bg="#0F1115")
        answer_frame.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        scrollbar = tk.Scrollbar(answer_frame)
        scrollbar.pack(side="right", fill="y")

        answer_text = tk.Text(
            answer_frame,
            height=8,
            bg="#0F1115",
            fg="#E2E8F0",
            relief="flat",
            font=(self.font_family, 10),
            wrap="word",
            yscrollcommand=scrollbar.set
        )
        answer_text.pack(side="left", fill="both", expand=True, padx=8, pady=6)
        scrollbar.config(command=answer_text.yview)

        ai.set_text_widget(answer_text, "Введите запрос и нажмите Отправить")

        def trigger_ai(event=None):
            ai.send_from_entry(prompt_entry, answer_text, self.root)

        prompt_entry.bind("<Return>", trigger_ai)

        send_btn = tk.Button(
            self.ai_panel,
            text="Отправить",
            bg="#0284C7",
            fg="#FFFFFF",
            activebackground="#0369A1",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            padx=16,
            pady=6,
            command=trigger_ai
        )
        send_btn.pack(pady=(0, 14))
        UI_logic.on_cursor(send_btn, "#1F90CF", "#0369A1")

    def open_functions_panel(self):
        if self.menu_panel is not None:
            if self.menu_panel.winfo_exists():
                self.menu_panel.place(x=16, y=58, anchor="nw")
                self.menu_panel.lift()
                return

        if self.is_admin:
            panel_height = 250
        else:
            panel_height = 215

        self.menu_panel = tk.Frame(
            self.frame,
            width=215,
            height=panel_height,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.menu_panel.place(x=16, y=58, anchor="nw")
        self.menu_panel.pack_propagate(False)

        close_btn = tk.Button(
            self.menu_panel,
            text="×",
            bg="#161A22",
            fg="#94A3B8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 11, "bold"),
            command=self.menu_panel.place_forget
        )
        close_btn.place(relx=1.0, rely=0.0, x=-8, y=4, anchor="ne")
        UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

        tk.Label(
            self.menu_panel,
            text="Функции",
            fg="#94A3B8",
            bg="#161A22",
            font=("Consolas", 10, "bold")
        ).pack(anchor="w", padx=12, pady=(10, 8))

        reviews_btn = tk.Button(
            self.menu_panel,
            text="Отзывы",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            padx=12,
            pady=6,
            command=lambda: reviews_module.open_reviews_panel(self)
        )
        if self.is_admin:
            reviews_btn.config(text="Просмотр отзывов")
        else:
            reviews_btn.config(text="Отзыв к администрации")

        reviews_btn.pack(fill="x", padx=12)
        UI_logic.on_cursor(reviews_btn, "#4C5773", "#333C52")

        ai_btn = tk.Button(
            self.menu_panel,
            text="ИИ",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            padx=12,
            pady=6,
            command=self.open_ai_panel
        )
        ai_btn.pack(fill="x", padx=12, pady=(8, 0))
        UI_logic.on_cursor(ai_btn, "#4C5773", "#333C52")

        settings_btn = tk.Button(
            self.menu_panel,
            text="Настройки",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(self.font_family, 10, "bold"),
            padx=12,
            pady=6,
            command=lambda: settings_module.open_settings_panel(self)
        )
        settings_btn.pack(fill="x", padx=12, pady=(8, 0))
        UI_logic.on_cursor(settings_btn, "#4C5773", "#333C52")

        if self.is_admin:
            del_user_btn = tk.Button(
                self.menu_panel,
                text="Удаление пользователя",
                bg="#262D3D",
                fg="#E2E8F0",
                activebackground="#333C52",
                activeforeground="#FFFFFF",
                relief="flat",
                bd=0,
                cursor="hand2",
                font=(self.font_family, 10, "bold"),
                padx=12,
                pady=6,
                command=self.open_delete_user_panel
            )
            del_user_btn.pack(fill="x", padx=12, pady=(8, 0))
            UI_logic.on_cursor(del_user_btn, "#4C5773", "#333C52")

    def open_profile_panel(self, role, username, photo, text, fg_color):
        if self.profile_panel is not None:
            if self.profile_panel.winfo_exists():
                self.profile_panel.place(relx=0.5, rely=0.5, anchor="center")
                self.profile_panel.lift()
                return

        self.profile_panel = tk.Frame(
            self.frame,
            width=340,
            height=230,
            bg="#161A22",
            highlightbackground="#2B3242",
            highlightthickness=1
        )
        self.profile_panel.place(relx=0.5, rely=0.5, anchor="center")
        self.profile_panel.pack_propagate(False)

        close_btn = tk.Button(
            self.profile_panel,
            text="×",
            bg="#161A22",
            fg="#94A3B8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 12, "bold"),
            command=self.profile_panel.place_forget
        )
        close_btn.place(relx=1.0, rely=0.0, x=-10, y=6, anchor="ne")
        UI_logic.on_cursor(close_btn, "#262D3D", "#161A22")

        if photo is not None:
            self.profile_photo = photo
            avatar_label = tk.Label(
                self.profile_panel,
                image=self.profile_photo,
                bg="#161A22",
                bd=0
            )
            avatar_label.image = self.profile_photo
            avatar_label.pack(pady=(22, 10))
        else:
            if role == "admin":
                role_text = "ADMIN"
            else:
                role_text = "USER"

            tk.Label(
                self.profile_panel,
                text=role_text,
                fg=fg_color,
                bg="#161A22",
                font=("Consolas", 12, "bold")
            ).pack(pady=(26, 10))

        tk.Label(
            self.profile_panel,
            text=text,
            fg=fg_color,
            bg="#161A22",
            font=("Consolas", 11, "bold"),
            wraplength=300,
            justify="center"
        ).pack(padx=14, pady=6)

        back_btn = tk.Button(
            self.profile_panel,
            text="Выйти",
            bg="#262D3D",
            fg="#E2E8F0",
            activebackground="#333C52",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 10, "bold"),
            command=self.back_to_the_registration_frame
        )
        back_btn.pack(pady=(8, 0))
        UI_logic.on_cursor(back_btn, "#4C5773", "#333C52")

    def handle_submit(self):
        self.login_val = self.login_entry.get().strip()
        self.password_val = self.password_entry.get().strip()

        if not self.login_val:
            self.status_label.config(text="Введите логин", fg="#F87171")
            return

        if self.mode == "register":
            confirm_val = self.confirm_entry.get().strip()
            if len(self.password_val) < 8:
                self.status_label.config(text="Пароль должен быть не меньше 8 символов", fg="#F87171")
            else:
                if self.password_val != confirm_val:
                    self.status_label.config(text="Пароли не совпадают", fg="#F87171")
                else:
                    ok, message = UI_logic.register(self.login_val, self.password_val)
                    if ok:
                        self.status_label.config(text=message, fg="#4ADE80")
                        UI_logic.clear(self.confirm_entry, self.password_entry, self.login_entry)
                    else:
                        self.status_label.config(text=message, fg="#F87171")
        else:
            if not self.password_val:
                self.status_label.config(text="Введите пароль", fg="#F87171")
                return

            ok, message, is_admin = UI_logic.login(self.login_val, self.password_val)
            if ok:
                UI_logic.clear(self.confirm_entry, self.password_entry, self.login_entry)
                for i in self.root.winfo_children():
                    if i not in self.whitelist:
                        i.destroy()
                for child in self.frame.winfo_children():
                    if child not in self.whitelist:
                        child.destroy()

                if is_admin:
                    self.create_page(True)
                else:
                    self.create_page(False)
            else:
                self.status_label.config(text=message, fg="#F87171")

    def create_page(self, isAdmin):
        self.is_admin = isAdmin
        if isAdmin:
            role = "admin"
            text = f"Добро пожаловать, администратор - {self.login_val}."
            fg_color = "#FF2E2E"
            img_path = self.admin_path
        else:
            role = "user"
            text = f"Добро пожаловать, {self.login_val}!"
            fg_color = "#FFFFFF"
            img_path = self.user_path

        self.profile_photo = None
        if os.path.exists(img_path):
            try:
                self.profile_photo = tk.PhotoImage(file=img_path)
            except tk.TclError:
                self.profile_photo = None

        btn_kwargs = {
            "bg": "#161A22",
            "activebackground": "#262D3D",
            "relief": "flat",
            "bd": 0,
            "cursor": "hand2",
            "command": lambda u=self.login_val, r=role, t=text, c=fg_color: self.open_profile_panel(
                role=r,
                username=u,
                photo=self.profile_photo,
                text=t,
                fg_color=c
            )
        }
        if self.profile_photo is not None:
            btn_kwargs["image"] = self.profile_photo
        else:
            if isAdmin:
                btn_kwargs["text"] = "ADMIN"
            else:
                btn_kwargs["text"] = "USER"
            btn_kwargs["fg"] = fg_color
            btn_kwargs["font"] = ("Consolas", 10, "bold")

        profilebtn = tk.Button(self.frame, **btn_kwargs)
        profilebtn.image = self.profile_photo
        profilebtn.place(relx=1.0, rely=0.0, x=-16, y=16, anchor="ne")
        UI_logic.on_cursor(profilebtn, "#3B414D", "#161A22")

        functions_btn = tk.Button(
            self.frame,
            text="Функции",
            bg="#161A22",
            fg="#38BDF8",
            activebackground="#262D3D",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Consolas", 10, "bold"),
            padx=14,
            pady=8,
            command=self.open_functions_panel
        )
        functions_btn.place(x=16, y=16, anchor="nw")
        UI_logic.on_cursor(functions_btn, "#262D3D", "#161A22")

    def switch_mode(self, mode):
        self.mode = mode
        self.status_label.config(text="", fg="#94A3B8")

        if mode == "login":
            self.root.title("IRS© — Community Login")
            self.login_selection.config(bg="#0284C7", fg="#FFFFFF")
            self.reg_selection.config(bg="#161A22", fg="#94A3B8")
            self.confirm_label.pack_forget()
            self.confirm_entry.pack_forget()
            self.register_btn.config(text="Войти")
        else:
            self.root.title("IRS© — Community Registration")
            self.reg_selection.config(bg="#0284C7", fg="#FFFFFF")
            self.login_selection.config(bg="#161A22", fg="#94A3B8")
            self.confirm_label.pack_forget()
            self.confirm_entry.pack_forget()
            self.status_label.pack_forget()
            self.btn_frame.pack_forget()
            self.confirm_label.pack(anchor="w", padx=55)
            self.confirm_entry.pack(pady=6)
            self.status_label.pack(pady=4)
            self.btn_frame.pack()
            self.register_btn.config(text="Регистрация")

    def setup(self):
        self.root.mainloop()


if __name__ == "__main__":
    init_logo(0.1)
    input("Нажмите Enter для продолжения...")
    app = IRS_Registration()
    app.setup()
