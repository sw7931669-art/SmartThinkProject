class StudentSession:

    def __init__(self):

        self.reset()

    def reset(self):

        # Current exercise
        self.subject = ""
        self.question = ""
        self.student_answer = ""

        # Counters
        self.questions_asked = 0
        self.hints_used = 0
        self.solutions_used = 0

        # Hint system
        self.previous_hints = []
        self.last_hint = ""

        # Solution
        self.solution_unlocked = False

        # Thinking Points
        self.thinking_points = 0

        # AI Dependency
        self.dependency_score = 0

    def new_question(self):

        self.questions_asked += 1
        self.update_dependency()

    def add_hint(self, hint):

        self.hints_used += 1
        self.previous_hints.append(hint)
        self.last_hint = hint

        self.update_dependency()

    def unlock_solution(self):

        if self.hints_used >= 1:

            self.solution_unlocked = True
            self.solutions_used += 1

            self.update_dependency()

            return True

        return False

    def update_dependency(self):

        score = (
            self.questions_asked * 2 +
            self.hints_used * 8 +
            self.solutions_used * 20
        )

        if score > 100:
            score = 100

        self.dependency_score = score

    def calculate_points(self):

        if self.hints_used == 0:
            self.thinking_points += 10

        elif self.hints_used == 1:
            self.thinking_points += 3

        elif self.hints_used == 2:
            self.thinking_points += 2
            