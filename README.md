# 🤖 AgentOS

**A multi-agent AI workflow where three agents plan, critique and deliver.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?logo=google&logoColor=white)

## ✨ How it works

```mermaid
graph LR
    A[Your task] --> B[🧭 Planner]
    B --> C[🔍 Analyzer]
    C --> D[🚀 Executor]
    D --> E[Final answer]
```

| Agent | Role |
|---|---|
| Planner | Breaks the task into steps |
| Analyzer | Finds risks and improvements |
| Executor | Produces the final answer |

## ⚙️ Setup

```bash
git clone https://github.com/balususrikeerthi07-cmd/AgentOS.git
cd AgentOS
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file:

```
GOOGLE_API_KEY=your_key_here
```

## ▶️ Run

```bash
python -m app.main
```

## 🛣️ Roadmap

- [ ] Add tools such as web search
- [ ] Add memory between tasks
- [ ] Build a web interface
