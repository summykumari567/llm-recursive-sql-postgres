from db import get_connection
from llm import generate_recursive_sql, nl_explain

def org_question(question):
    conn = get_connection()

    sql = generate_recursive_sql(question)
    print("Generated SQL:\n", sql)

    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()

    explanation = nl_explain(question, rows)
    return explanation


if __name__ == "__main__":
    question = "Show hierarchy under CTO"
    answer = org_question(question)

    print("\nFinal Answer:\n", answer)