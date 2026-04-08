import pandas as pd
import re

# Load datasets
df_egypt = pd.read_excel(r"data/sheets/AI_Specializations_Egypt_Salaries_2026.xlsx")
df_global = pd.read_excel(r"data/sheets/AI_Specialization_Salaries_2026.xlsx")


# Helper: convert salary range → average number
def parse_salary_range(salary_str):
    if pd.isna(salary_str):
        return None

    # Remove $, commas, +
    salary_str = str(salary_str).replace("$", "").replace(",", "").replace("+", "")

    # Extract numbers
    numbers = re.findall(r"\d+", salary_str)

    if len(numbers) == 2:
        low, high = int(numbers[0]), int(numbers[1])
        return (low + high) / 2

    elif len(numbers) == 1:
        return int(numbers[0])

    return None


# 🔹 Preprocess GLOBAL 
df_global["salary_clean"] = df_global["Salary Range (USD/Year)"].apply(parse_salary_range)

# 🔹 Preprocess EGYPT 
df_egypt["salary_clean"] = df_egypt["Salary"].apply(parse_salary_range)


def query_sheets(question: str) -> str:
    question = question.lower()

    # 🔹 Choose dataset
    if "egypt" in question:
        data = df_egypt
        source = "Egypt dataset"
    else:
        data = df_global
        source = "Global dataset"

    # 🔹 Filter by role (smart match)
    roles = data["Role"].dropna().unique()
    selected_role = None

    for role in roles:
        if role.lower() in question:
            selected_role = role
            data = data[data["Role"] == role]
            break

    # 🔹 Filter by experience
    if "junior" in question:
        data = data[data["Experience"].str.contains("Junior", case=False, na=False)]
    elif "middle" in question:
        data = data[data["Experience"].str.contains("Middle", case=False, na=False)]
    elif "senior" in question:
        data = data[data["Experience"].str.contains("Senior", case=False, na=False)]

    # 🔹 Salary query
    if "salary" in question:
        avg_salary = data["salary_clean"].mean()

        role_text = f" for {selected_role}" if selected_role else ""

        return f"The average AI salary{role_text} is approximately {avg_salary:.2f}. Source: {source}."

    # 🔹 Roles list
    if "role" in question or "job" in question:
        roles_list = ", ".join(roles[:5])
        return f"Common AI roles include: {roles_list}. Source: {source}."

    return "I could not find a clear answer in the Sheets dataset."