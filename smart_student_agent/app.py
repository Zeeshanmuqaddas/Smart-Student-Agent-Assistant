# app.py
import chainlit as cl
from agents.note_agent import NoteAgent
from agents.qa_agent import QAAgent
from agents.summary_agent import SummaryAgent
from agents.schedule_agent import ScheduleAgent

# Start chat
@cl.on_chat_start
async def start():
    await cl.Message(
        content="📚 Welcome to Smart Student Agent Assistant! \n\n"
                "Options:\n"
                "1️⃣ Type: `note <topic>` to create notes\n"
                "2️⃣ Type: `qa <your question>` to ask Q&A\n"
                "3️⃣ Type: `summary <your text>` to summarize text\n"
                "4️⃣ Type: `schedule <subject> <hours>` to create a study schedule"
    ).send()

# Handle user messages
@cl.on_message
async def main(message: cl.Message):
    user_input = message.content.strip()

    if user_input.startswith("note "):
        topic = user_input[5:]
        agent = NoteAgent()
        result = agent.create_notes(topic)
        await cl.Message(content=result).send()

    elif user_input.startswith("qa "):
        question = user_input[3:]
        agent = QAAgent()
        result = agent.answer_question(question)
        await cl.Message(content=result).send()

    elif user_input.startswith("summary "):
        text = user_input[8:]
        agent = SummaryAgent()
        result = agent.summarize(text)
        await cl.Message(content=result).send()

    elif user_input.startswith("schedule "):
        try:
            parts = user_input.split(" ")
            subject = parts[1]
            hours = parts[2]
            agent = ScheduleAgent()
            result = agent.create_schedule(subject, hours)
            await cl.Message(content=result).send()
        except:
            await cl.Message(content="⚠️ Format: `schedule <subject> <hours>`").send()

    else:
        await cl.Message(
            content="❓ Command not recognized.\nTry:\n- `note ai`\n- `qa what is python`\n- `summary your text`\n- `schedule math 2`"
        ).send()
