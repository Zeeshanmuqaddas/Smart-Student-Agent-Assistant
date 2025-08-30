# agents/qa_agent.py

class QAAgent:
    def __init__(self):
        pass

    def answer_question(self, question: str) -> str:
        # Simple logic – future mein AI/LLM add kar sakte ho
        answers = {
            "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence in machines.",
            "who is einstein": "Albert Einstein was a physicist who developed the theory of relativity.",
            "what is python": "Python is a high-level, interpreted programming language."
        }

        return answers.get(question.lower(), "Sorry, I don't know the answer to that yet.")
