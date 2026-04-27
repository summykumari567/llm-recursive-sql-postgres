# 🚀 LLM-Guided Recursive SQL for Hierarchical Data (PostgreSQL)

## 📌 Overview

This project builds an **LLM-powered system** that dynamically generates **recursive SQL queries (WITH RECURSIVE)** to explore hierarchical data such as org charts.

It allows users to:

* Ask natural language questions
* Automatically generate SQL queries using an LLM
* Execute queries on PostgreSQL
* Convert results into human-readable explanations

👉 Useful for querying complex hierarchical data without writing SQL manually.

---

## 🧠 How It Works

1. **User asks a question**

   * Example: “Show hierarchy under CTO”

2. **LLM generates SQL**

   * Uses `WITH RECURSIVE` to traverse hierarchy

3. **Execute query**

   * Runs on PostgreSQL database

4. **LLM explains results**

   * Converts raw rows into natural language

---

## 📂 Project Structure

```bash id="9lj7r8"
llm-recursive-sql-postgres/
│── main.py        # Main execution
│── db.py          # DB connection
│── llm.py         # LLM logic
│── schema.sql     # Table + sample data
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="0y8d1n"
pip install -r requirements.txt
```

---

## 🗄️ Setup PostgreSQL

### Create Database

```sql id="7c6f0a"
CREATE DATABASE org_db;
```

### Create Table & Data

```bash id="8t2m4b"
psql -U postgres -d org_db -f schema.sql
```

---

## ▶️ Run Project

```bash id="p3g2c9"
python main.py
```

---

## 🧪 Example Query

```bash id="n4r7d1"
"Show all employees under CTO"
```

---

## 🧾 Example Output

```bash id="k8m2v0"
CTO manages Manager A and Manager B.
Manager A manages Engineer 1 and Engineer 2.
Manager B manages Engineer 3.
```

---

## 🧠 Real Use Case

If you're building:

* HR analytics system
* Org chart explorer
* Reporting hierarchy tools

👉 This system enables:

* Querying hierarchy without SQL knowledge
* Dynamic exploration of relationships
* Human-readable insights

---

## 🛠️ Tech Stack

* Python
* PostgreSQL
* Psycopg2
* OpenAI API

---

## 🔥 Future Improvements

* 🔐 SQL validation (prevent unsafe queries)
* 🔗 Shortest path between employees
* 📊 Graph visualization (org chart UI)
* 🌐 FastAPI endpoint for API access
* ⚡ Caching frequently asked queries

---

## 💡 Key Idea

> Combine LLM + Recursive SQL
> to simplify complex hierarchical queries

---

## 📜 License

MIT License
