from dataclasses import dataclass


@dataclass
class Question:

    subject: str

    question: str

    answer: str

    solution: str


@dataclass
class Hint:

    strategy: str

    content: str


@dataclass
class StudentState:

    hints_used: int = 0

    dependency_score: float = 0

    thinking_points: int = 0

    show_answer_used: bool = False