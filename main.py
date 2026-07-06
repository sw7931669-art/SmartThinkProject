import customtkinter as ctk
from tkinter import messagebox

from ai.ai_engine import SmartThinkAI
from student_session import StudentSession

from ui.welcome import WelcomeScreen
from ui.subjects import SubjectsScreen
from ui.question import QuestionScreen
from ui.progress import ProgressScreen
from ui.assistant import AssistantScreen


ctk.set_appearance_mode("Light")

app = ctk.CTk()

app.title("Smart Think")
app.geometry("450x800")
app.resizable(False, False)

ai = SmartThinkAI()
session = StudentSession()


def show_subjects():

    welcome.pack_forget()
    question.pack_forget()
    progress.pack_forget()
    assistant.pack_forget()

    subjects.pack(fill="both", expand=True)


def open_question(subject):

    subjects.pack_forget()

    session.reset()
    session.subject = subject

    question.subject_label.configure(text=subject)

    question.question.delete("1.0", "end")
    question.answer.delete(0, "end")

    question.hint_box.configure(state="normal")
    question.hint_box.delete("1.0", "end")
    question.hint_box.insert(
        "1.0",
        "Press 'Hint' whenever you need help thinking."
    )
    question.hint_box.configure(state="disabled")

    question.pack(fill="both", expand=True)


def show_progress():

    progress.points_label.configure(
        text=f"Thinking Points: {session.thinking_points}"
    )

    progress.dependency_label.configure(
        text=f"AI Dependency: {session.dependency_score}%"
    )

    progress.hints_label.configure(
        text=f"Hints Used: {session.hints_used}"
    )

    progress.solutions_label.configure(
        text=f"Solutions Unlocked: {'Yes' if session.solution_unlocked else 'No'}"
    )

    question.pack_forget()

    progress.pack(fill="both", expand=True)


def back_to_question():

    progress.pack_forget()

    question.pack(fill="both", expand=True)


def show_assistant():

    session.question = question.question.get("1.0", "end").strip()

    assistant.update_coach(
        session.dependency_score
    )

    if session.question != "":

        advice = ai.generate_coach_advice(
            session.subject,
            session.question,
            session.dependency_score
        )

        assistant.advice.configure(state="normal")
        assistant.advice.delete("1.0", "end")
        assistant.advice.insert("1.0", advice)
        assistant.advice.configure(state="disabled")

    question.pack_forget()

    assistant.pack(fill="both", expand=True)


def back_from_assistant():

    assistant.pack_forget()

    question.pack(fill="both", expand=True)

def check_answer():

    session.question = question.question.get("1.0", "end").strip()
    session.student_answer = question.answer.get().strip()
    session.new_question()

    if session.question == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your question."
        )
        return

    if session.student_answer == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your answer."
        )
        return

    subject_result = ai.check_subject(
        session.subject,
        session.question
    )

    if not subject_result.get("belongs"):

        messagebox.showwarning(
            "Wrong Subject",
            f"This question belongs to {subject_result.get('correct_subject')}."
        )

        return

    result = ai.check_answer(
        session.subject,
        session.question,
        session.student_answer
    )

    status = result.get("status")

    if status == "correct":

        session.calculate_points()

        messagebox.showinfo(
            "Correct",
            "✅ Correct!"
        )

    elif status == "incorrect":

        messagebox.showinfo(
            "Incorrect",
            "❌ Incorrect."
        )

    else:

        messagebox.showerror(
            "Error",
            "Unexpected AI response."
        )


def show_hint():

    session.question = question.question.get("1.0", "end").strip()

    if session.question == "":

        messagebox.showwarning(
            "Warning",
            "Please enter your question first."
        )

        return

    hint = ai.generate_hint(
        session.subject,
        session.question,
        session.previous_hints
    )

    session.add_hint(hint)

    question.hint_box.configure(state="normal")
    question.hint_box.delete("1.0", "end")
    question.hint_box.insert("1.0", hint)
    question.hint_box.configure(state="disabled")


def unlock_solution():

    session.question = question.question.get("1.0", "end").strip()

    if session.question == "":

        messagebox.showwarning(
            "Warning",
            "Please enter your question first."
        )
        return

    if not session.unlock_solution():

        messagebox.showinfo(
            "Solution Locked",
            "You must request at least one hint before unlocking the solution."
        )

        return

    solution = ai.generate_solution(
        session.subject,
        session.question
    )

    messagebox.showinfo(
        "Solution",
        solution
    )
welcome = WelcomeScreen(app)

subjects = SubjectsScreen(app, open_question)

question = QuestionScreen(app)

progress = ProgressScreen(app)

assistant = AssistantScreen(app)


# ===== Button Connections =====

welcome.start_button.configure(
    command=show_subjects
)

question.subjects_btn.configure(
    command=show_subjects
)

question.progress_btn.configure(
    command=show_progress
)

question.assistant_btn.configure(
    command=show_assistant
)

question.check_btn.configure(
    command=check_answer
)

question.hint_btn.configure(
    command=show_hint
)

question.solution_btn.configure(
    command=unlock_solution
)

progress.back_btn.configure(
    command=back_to_question
)

assistant.back_btn.configure(
    command=back_from_assistant
)


# ===== Start Application =====

welcome.pack(
    fill="both",
    expand=True
)

app.mainloop() 
