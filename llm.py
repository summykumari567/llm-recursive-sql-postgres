import openai

openai.api_key = "YOUR_API_KEY"

def generate_recursive_sql(question):
    prompt = f"""
    Generate a PostgreSQL recursive CTE query for this question:
    {question}

    Table: employees(id, name, manager_id)

    Return only SQL.
    """

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def nl_explain(question, rows):
    prompt = f"""
    Question: {question}
    Data: {rows}

    Explain the hierarchy in simple terms.
    """

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content