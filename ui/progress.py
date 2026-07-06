import customtkinter as ctk

from utils.theme import *


class ProgressScreen(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master, fg_color=BACKGROUND)

        title = ctk.CTkLabel(
            self,
            text="Your Progress",
            font=TITLE_FONT,
            text_color=PRIMARY
        )
        title.pack(pady=(25, 25))

        self.points_label = ctk.CTkLabel(
            self,
            text="Thinking Points: 0",
            font=BUTTON_FONT
        )
        self.points_label.pack(pady=10)

        self.dependency_label = ctk.CTkLabel(
            self,
            text="AI Dependency: 0%",
            font=BUTTON_FONT
        )
        self.dependency_label.pack(pady=10)

        self.hints_label = ctk.CTkLabel(
            self,
            text="Hints Used: 0",
            font=BUTTON_FONT
        )
        self.hints_label.pack(pady=10)

        self.solutions_label = ctk.CTkLabel(
            self,
            text="Solutions Unlocked: 0",
            font=BUTTON_FONT
        )
        self.solutions_label.pack(pady=10)

        self.back_btn = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            height=45,
            fg_color=PRIMARY,
            hover_color=PRIMARY_HOVER,
            font=BUTTON_FONT
        )
        self.back_btn.pack(pady=(35, 20))
        