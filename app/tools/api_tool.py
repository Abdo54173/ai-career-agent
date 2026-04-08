import requests
import os
from dotenv import load_dotenv

load_dotenv()


def get_jobs(query: str) -> str:
    url = "https://jsearch.p.rapidapi.com/search"

    headers = {
        "X-RapidAPI-Key": os.getenv("RAPIDAPI_KEY"),
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
}

    params = {
        "query": query,
        "num_pages": "1"
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        jobs = data.get("data", [])[:3]

        if not jobs:
            return "No jobs found from API."

        result = "Available jobs:\n"

        for job in jobs:
            title = job.get("job_title", "Unknown")
            company = job.get("employer_name", "Unknown")

            result += f"- {title} at {company}\n"

        result += "\nSource: Real API"

        return result

    except Exception as e:
        return f"API error: {str(e)}"