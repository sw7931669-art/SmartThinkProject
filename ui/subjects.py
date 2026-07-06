import customtkinter as ctk
from utils.theme import *


class SubjectsScreen(ctk.CTkFrame):

    def __init__(self, master, open_question):

        super().__init__(master, fg_color=BACKGROUND)

        title = ctk.CTkLabel(
            self,
            text="Choose Your Subject",
            font=TITLE_FONT,
            text_color=PRIMARY
        )
        title.pack(pady=(40, 30))

        subjects = [
           
    ("📘 Mathematics", BLUE),
    ("🧪 Physics", PURPLE),
    ("🌿 Natural Sciences", GREEN),
    ("📖 Arabic", ORANGE),
    ("🌍 History & Geography", "#F4B400"),
    ("🇬🇧 English", "#00B8D9"),
    ("🇫🇷 French", "#3F51B5"),
        ]

        self.buttons = []

        for name, color in subjects:

            btn = ctk.CTkButton(
                self,
                text=name,
                width=320,
                height=55,
                corner_radius=18,
                fg_color=color,
                hover_color=color,
                font=BUTTON_FONT,
                command=lambda s=name: open_question(s)
            )

            btn.pack(pady=8)

            self.buttons.append(btn)