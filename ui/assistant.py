import customtkinter as ctk
from utils.theme import *


class AssistantScreen(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master, fg_color=BACKGROUND)

        title = ctk.CTkLabel(
            self,
            text="🤖 AI Coach",
            font=TITLE_FONT,
            text_color=PRIMARY
        )
        title.pack(pady=(20, 15))

        self.card = ctk.CTkFrame(
            self,
            width=360,
            height=500,
            corner_radius=20,
            fg_color=CARD
        )

        self.card.pack(pady=10)
        self.card.pack_propagate(False)

        dependence = ctk.CTkLabel(
            self.card,
            text="AI Dependency",
            font=("Tahoma", 18, "bold"),
            text_color=TEXT
        )
        dependence.pack(pady=(25, 5))

        self.score = ctk.CTkLabel(
            self.card,
            text="0%",
            font=("Tahoma", 40, "bold"),
            text_color=ORANGE
        )
        self.score.pack()

        advice_title = ctk.CTkLabel(
            self.card,
            text="💡 AI Advice",
            font=("Tahoma", 18, "bold"),
            text_color=PRIMARY
        )
        advice_title.pack(pady=(35, 10))

        self.advice = ctk.CTkTextbox(
            self.card,
            width=300,
            height=170,
            corner_radius=15,
            font=TEXT_FONT
        )

        self.advice.pack()

        self.advice.configure(state="disabled")

        self.back_btn = ctk.CTkButton(
            self,
            text="Back",
            width=180,
            fg_color=PRIMARY,
            hover_color=PRIMARY_HOVER,
            font=BUTTON_FONT
        )

        self.back_btn.pack(pady=20)

    def update_coach(self, dependency):

        self.score.configure(text=f"{dependency}%")

        if dependency < 30:

            advice = (
                "Excellent!\n\n"
                "You rely mainly on your own thinking.\n"
                "Keep solving problems independently."
            )

        elif dependency < 60:

            advice = (
                "Good balance.\n\n"
                "Use hints only when you are truly stuck."
            )

        elif dependency < 80:

            advice = (
                "Be careful.\n\n"
                "Try thinking longer before requesting hints."
            )

        else:

            advice = (
                "High AI dependency detected.\n\n"
                "Challenge yourself to solve the next questions without hints."
            )

        self.advice.configure(state="normal")
        self.advice.delete("1.0", "end")
        self.advice.insert("1.0", advice)
        self.advice.configure(state="disabled")
        