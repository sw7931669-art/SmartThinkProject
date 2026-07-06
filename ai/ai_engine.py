import json

from openai import OpenAI

from config import OPENROUTER_API_KEY, MODEL_NAME, BASE_URL

from ai.prompts import (
    CHECK_ANSWER_PROMPT,
    HINT_PROMPT,
    SOLUTION_PROMPT,
    COACH_PROMPT
)


class SmartThinkAI:

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url=BASE_URL
        )

    def _ask(self, system_prompt, user_prompt):

        response = self.client.chat.completions.create(

            model=MODEL_NAME,

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],

            temperature=0.3

        )

        return response.choices[0].message.content


    def check_subject(self, subject, question):

        prompt = f"""
Selected subject:
{subject}

Student question:
{question}

Determine whether the student's question belongs to the selected subject.

Return ONLY valid JSON.

If it belongs:

{{
    "belongs": true
}}

If it does not belong:

{{
    "belongs": false,
    "correct_subject": "Write the correct subject"
}}
"""

        result = self._ask(
            CHECK_ANSWER_PROMPT,
            prompt
        )

        try:
            return json.loads(result)

        except Exception:

            return {
                "belongs": False,
                "correct_subject": "Unknown"
            }


    def check_answer(self, subject, question, student_answer):

        prompt = f"""
Selected subject:
{subject}

Student question:
{question}

Student answer:
{student_answer}
"""

        result = self._ask(
            CHECK_ANSWER_PROMPT,
            prompt
        )

        try:
            return json.loads(result)

        except Exception:

            return {
                "status": "error"
            }
        
    def generate_hint(self, subject, question, previous_hints):

        prompt = f"""
Selected subject:
{subject}

Student question:
{question}

Previous hints:
{previous_hints}

Generate ONE educational hint.

Do not repeat previous hints.
"""

        return self._ask(
            HINT_PROMPT,
            prompt
        )


    def generate_solution(self, subject, question):

        prompt = f"""
Selected subject:
{subject}

Student question:
{question}

Provide the complete final solution.
"""

        return self._ask(
            SOLUTION_PROMPT,
            prompt
        )


    def generate_coach_advice(self, subject, question, dependency_score):

        prompt = f"""
Selected subject:
{subject}

Student question:
{question}

AI Dependency Score:
{dependency_score}%

Generate personalized study advice.

Requirements:

- Detect the exact lesson from the student's question.
- Give study advice ONLY for that lesson.
- Recommend practical exercises.
- Mention common mistakes students make.
- If the dependency score is high, encourage independent thinking.
- Never reveal the answer.
- Never solve the question.

Write between 4 and 7 short bullet points.
"""

        return self._ask(
            COACH_PROMPT,
            prompt
        )