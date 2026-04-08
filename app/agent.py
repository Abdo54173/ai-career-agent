from groq import Groq
from app.config import GROQ_API_KEY

from app.tools.pdf_tool import ask_pdf
from app.tools.sheets_tool import query_sheets
from app.tools.api_tool import get_jobs

from app.workflows.report_generator import generate_report

from app.services.exporter import save_report_pdf, send_email
import re

client = Groq(api_key=GROQ_API_KEY)

#  Simple memory (global)
memory = []


def choose_tool(conversation: str) -> str:
    prompt = f"""
You are an AI agent. Choose the BEST tool for the question.

Tools:
- pdf → for explanations, concepts, roadmaps
- sheets → for salary, statistics, structured data
- api → for jobs, hiring

Rules:
- salary → sheets
- jobs → api
- otherwise → pdf

Respond ONLY with:
pdf OR sheets OR api

Conversation:
{conversation}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content.strip().lower()



def run_agent(question: str) -> str:
    global memory

    #  save user message
    memory.append({"role": "user", "content": question})

    #  build history
    history = "\n".join([f"{m['role']}: {m['content']}" for m in memory])

    #  1. HANDLE REPORT (multi-step workflow)
    if "report" in question.lower():
        print("[Agent]: generating report (multi-step)")

        report = generate_report(question)

        # 🔹 save pdf
        save_msg = save_report_pdf(report)

        # 🔹 check if user wants email
        email_match = re.search(r"\S+@\S+", question)

        if "email" in question.lower() and email_match:
            email = email_match.group()
            email_msg = send_email(report, email)

            result = (
                report
                + f"\n\n📄 {save_msg}"
                + f"\n📧 {email_msg}"
            )
        else:
            result = report + f"\n\n📄 {save_msg}"

    #  2. NORMAL QUESTIONS (agent routing)
    else:
        tool = choose_tool(history)
        print(f"[Agent chose]: {tool}")

        try:
            if "sheets" in tool:
                result = query_sheets(question)

            elif "api" in tool:
                result = get_jobs(question)

            else:
                result = ask_pdf(question)

            # 🔹 fallback
            if "could not find" in result.lower():
                print("[Fallback] → using PDF")
                result = ask_pdf(question)

        except Exception as e:
            print("[Error] → fallback to PDF")
            result = ask_pdf(question)

    #  save assistant response
    memory.append({"role": "assistant", "content": result})

    return result