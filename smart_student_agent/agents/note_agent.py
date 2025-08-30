from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class NoteAgent:
    def create_notes(self, topic: str) -> str:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful note-taking assistant for students."},
                {"role": "user", "content": f"Make detailed study notes on: {topic}"}
            ]
        )
        return response.choices[0].message.content
