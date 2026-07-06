import customtkinter as ctk
from utils.theme import *


class QuestionScreen(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master, fg_color=BACKGROUND)

        # Subject
        self.subject_label = ctk.CTkLabel(
            self,
            text="Mathematics",
            font=TITLE_FONT,
            text_color=PRIMARY
        )
        self.subject_label.pack(pady=(20, 15))

        # Question Label
        question_label = ctk.CTkLabel(
            self,
            text="Question",
            font=BUTTON_FONT,
            text_color=PRIMARY
        )
        question_label.pack(anchor="w", padx=35)

        # Question Textbox
        self.question = ctk.CTkTextbox(
            self,
            width=360,
            height=150,
            corner_radius=15,
            font=TEXT_FONT
        )
        self.question.pack(pady=(5, 20))

        # Answer Label
        answer_label = ctk.CTkLabel(
            self,
            text="Your Answer",
            font=BUTTON_FONT,
            text_color=PRIMARY
        )
        answer_label.pack(anchor="w", padx=35)

        # Answer Entry
        self.answer = ctk.CTkEntry(
            self,
            width=360,
            height=45,
            placeholder_text="Write your answer..."
        )
        self.answer.pack(pady=(5, 20))

        # Check Button
        self.check_btn = ctk.CTkButton(
            self,
            text="Check Answer",
            width=300,
            height=45,
            fg_color=PRIMARY,
            hover_color=PRIMARY_HOVER,
            font=BUTTON_FONT
        )
        self.check_btn.pack(pady=6)

        # Hint Button
        self.hint_btn = ctk.CTkButton(
            self,
            text="Hint",
            width=300,
            height=45,
            fg_color=BLUE,
            hover_color=BLUE,
            font=BUTTON_FONT
        )
        self.hint_btn.pack(pady=6)

        # AI Hint Label
        hint_label = ctk.CTkLabel(
            self,
            text="AI Hint",
            font=BUTTON_FONT,
            text_color=PRIMARY
        )
        hint_label.pack(anchor="w", padx=35, pady=(15, 5))

        # AI Hint Box
        self.hint_box = ctk.CTkTextbox(
            self,
            width=360,
            height=120,
            corner_radius=15,
            font=TEXT_FONT
        )
        self.hint_box.pack(pady=(0, 15))

        self.hint_box.insert(
            "1.0",
            "Press 'Hint' whenever you need help thinking."
        )

        self.hint_box.configure(state="disabled")

        # Unlock Solution Button
        self.solution_btn = ctk.CTkButton(
            self,
            text="Unlock Solution",
            width=300,
            height=45,
            fg_color=ORANGE,
            hover_color=ORANGE,
            font=BUTTON_FONT
        )
        self.solution_btn.pack(pady=6)

        # Bottom Buttons
        bottom = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        bottom.pack(side="bottom", pady=20)

        self.subjects_btn = ctk.CTkButton(
            bottom,
            text="Subjects",
            width=110
        )
        self.subjects_btn.pack(side="left", padx=5)

        self.progress_btn = ctk.CTkButton(
            bottom,
            text="Progress",
            width=110
        )
        self.progress_btn.pack(side="left", padx=5)

        self.assistant_btn = ctk.CTkButton(
            bottom,
            text="AI Coach",
            width=110
        )
        self.assistant_btn.pack(side="left", padx=5)