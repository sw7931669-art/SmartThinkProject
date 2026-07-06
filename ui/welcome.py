import customtkinter as ctk
from utils.theme import *


class WelcomeScreen(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color=BACKGROUND)

        # ===============================
        # الحاوية الرئيسية
        # ===============================

        container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        container.pack(fill="both", expand=True)

        # ===============================
        # الشعار
        # ===============================

        logo = ctk.CTkLabel(
            container,
            text="🧠",
            font=("Segoe UI Emoji", 70)
        )

        logo.pack(pady=(60, 10))

        # ===============================
        # اسم التطبيق
        # ===============================

        title = ctk.CTkLabel(
            container,
            text="Smart Think",
            font=TITLE_FONT,
            text_color=PRIMARY
        )

        title.pack()

        # ===============================
        # الشعار النصي
        # ===============================

        slogan = ctk.CTkLabel(
            container,
            text="Think First, Learn Better",
            font=SUBTITLE_FONT,
            text_color=TEXT
        )

        slogan.pack(pady=(10, 35))

        # ===============================
        # البطاقة البيضاء
        # ===============================

        card = ctk.CTkFrame(
            container,
            width=360,
            height=250,
            fg_color=CARD,
            corner_radius=25
        )

        card.pack()

        card.pack_propagate(False)

        # ===============================
        # نص الترحيب
        # ===============================

        welcome = ctk.CTkLabel(
            card,
            text="Welcome!👋",
            font=("Tahoma", 22, "bold"),
            text_color=PRIMARY
        )

        welcome.pack(pady=(30, 15))

        # ===============================
        # الوصف
        # ===============================

        description = ctk.CTkLabel(
            card,
            text="""
Smart Think helps you solve problems by thinking first, not by receiving direct answers.
""",
            justify="center",
            font=TEXT_FONT,
            text_color=TEXT_LIGHT
        )

        description.pack()

        # ===============================
        # زر البداية
        # ===============================

        self.start_button = ctk.CTkButton(
            container,
            text="Start",
            width=220,
            height=55,
            corner_radius=25,
            fg_color=PRIMARY,
            hover_color=PRIMARY_HOVER,
            font=BUTTON_FONT
        )

        self.start_button.pack(side="bottom", pady=50)