from app.tools.pdf_tool import ask_pdf
from app.tools.sheets_tool import query_sheets
from groq import Groq
from app.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def generate_report(topic: str) -> str:
    # 🔹 Step 1: Get knowledge from PDF
    pdf_info = ask_pdf(f"Explain {topic} and career path")

    # 🔹 Step 2: Get salary data from Sheets
    salary_info = query_sheets(f"salary of {topic}")

    # 🔹 Step 3: Combine using LLM
    prompt = f"""
You are an AI career expert.

Create a professional report based on:

PDF Info:
{pdf_info}

Salary Info:
{salary_info}

Instructions:
- Write structured report
- Include:
  1. Overview
  2. Career Path
  3. Salary Insights
  4. Recommendations
- Be clear and professional
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content