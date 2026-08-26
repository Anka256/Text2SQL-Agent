# Text2SQL Agent

An agent that accepts natural language queries, generates SQL, executes it against a database, and returns formatted results. Built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain), with multi-turn conversation memory via a checkpointer.

## How it works

The agent is a small LangGraph graph with two nodes:

- **agent** — an LLM (via [OpenRouter](https://openrouter.ai)) that reads the conversation and the database schema, then either answers directly or calls a tool.
- **tools** — a `sql_tool` that executes the SQL query the agent generates against a local SQLite database.

The graph loops between `agent` and `tools` until the agent has enough information to answer, and conversation history is kept across turns using an in-memory checkpointer.

## Requirements

- Python 3.10–3.12
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- An [OpenRouter](https://openrouter.ai) API key

## Setup

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Copy `.env.example` to `.env` and fill in your API key:

   ```bash
   cp .env.example .env
   ```

3. Create the sample SQLite database (`my.db`), seeded with students, courses, exams, and enrollments:

   ```bash
   uv run db.py
   ```

## Usage

Start the chatbot:

```bash
uv run main.py
```

Type your question in natural language at the `You:` prompt. Type `q` to quit.

```
You: How many students are in the Computer Engineering department?
Bot: There are 4 students in the Computer Engineering department.
```

## Database schema

```
students     (id, name, age, department, gpa, passed)
courses      (id, name, department, credits)
exams        (id, student_id, course_id, midterm, final)
enrollments  (id, student_id, course_id, semester)
```

## License

This project is licensed under the [MIT License](LICENSE).
