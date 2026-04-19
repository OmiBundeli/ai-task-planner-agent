# 🧠 AI Task Planner Agent

An AI-powered task planning system that breaks down goals into structured steps and expands them into actionable plans using local LLMs.

---

## 🚀 Features

* 🔍 **Clarification Layer**
  Detects vague goals and asks follow-up questions

* 🧠 **Task Planning Agent**
  Converts goals into structured high-level steps

* ⚙️ **Execution Agent**
  Expands each step into actionable instructions

* ✅ **Step Validation**
  Ensures steps are logical, ordered, and clean

* 💾 **History Saving**
  Stores generated plans locally

* 🌐 **Streamlit UI**
  Interactive web interface for better usability

---

## 🧱 Architecture

```
User Input
   ↓
Clarifier → (asks question if needed)
   ↓
Planner → generates steps
   ↓
Validator → cleans & fixes steps
   ↓
Executor → expands steps
   ↓
Output (UI / CLI)
```

---

## ⚙️ Tech Stack

* Python 3.10+
* LangChain (modular structure)
* Ollama (Llama3.2 local model)
* Streamlit (UI)

---

## 📦 Installation

```bash
git clone https://github.com/your-username/ai-task-planner-agent.git
cd ai-task-planner-agent

python -m venv venv
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

## ▶️ Run (CLI)

```bash
python app.py
```

---

## 🌐 Run (Web UI)

```bash
streamlit run ui.py
```

---

## 📌 Example

**Input:**

```
Build muscle
```

**Output:**

```
1. Define fitness goals  
→ Set target muscle gain and timeframe  

2. Plan workout routine  
→ Create weekly strength training split  
...
```

---

## ⚠️ Limitations

* Uses local LLM → output may vary
* Not fully production-ready
* No external tool integration

---

## 🎯 Future Improvements

* Better output consistency
* Memory-based planning
* API/tool integration
* Deployment (Docker / Cloud)

---

## 👨‍💻 Author

Omkar Bundeli

---

## ⭐ If you found this useful

Give it a star on GitHub!