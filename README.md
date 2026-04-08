# 🤖 AI Career Agent System

## 📌 Overview

This project implements a **fully functional AI Agent system** capable of handling complex, multi-step tasks using multiple data sources.

Unlike traditional chatbots, this system:

* Understands user queries
* Decides the best data source
* Executes workflows
* Performs automated actions

---

## 🚀 Key Features

* 📄 **PDF Retrieval (RAG)** using FAISS
* 📊 **Structured Data Analysis** from Excel (Sheets)
* 🌐 **Real-time Data** using external API (RapidAPI - JSearch)
* 🧠 **LLM-based Decision Making**
* 🔁 **Multi-step Workflow Orchestration**
* 💾 **Conversation Memory**
* 🛟 **Fallback System**
* 📄 **PDF Report Generation**
* 📧 **Email Automation**
* 🖥️ **Interactive UI (Streamlit)**

---

## 🧠 System Architecture

```
User Input
    ↓
AI Agent (LLM Decision)
    ↓
Tool Selection
 ┌───────────────┬───────────────┬───────────────┐
 │     PDF       │    Sheets     │      API      │
 │ (RAG Search)  │ (Pandas)      │ (RapidAPI)    │
 └───────────────┴───────────────┴───────────────┘
    ↓
Multi-step Workflow (if needed)
    ↓
Final Output (Answer / Report)
    ↓
Automation (PDF / Email)
```

---

## ⚙️ How It Works

### 1️⃣ User Query

The user enters a question via API or UI.

---

### 2️⃣ Agent Decision

The system uses an LLM (Groq) to determine:

* Which tool to use (PDF / Sheets / API)

---

### 3️⃣ Data Retrieval

#### 📄 PDF Tool (RAG)

* Converts documents into embeddings
* Stores them in FAISS
* Retrieves relevant chunks using semantic search

#### 📊 Sheets Tool

* Uses Pandas for structured data
* Performs filtering and calculations (e.g. average salary)

#### 🌐 API Tool

* Connects to **RapidAPI (JSearch)**
* Fetches real-time job listings

---

### 4️⃣ Multi-step Workflow

If the query requires complex output (e.g., report):

```
PDF → Knowledge
Sheets → Salary Data
↓
LLM → Combine → Structured Report
```

---

### 5️⃣ Memory System

* Stores conversation history
* Enables contextual understanding across multiple queries

---

### 6️⃣ Fallback Mechanism

* If a tool fails or returns weak results
* The system automatically falls back to PDF

---

### 7️⃣ Automation

* Save report as PDF
* Send report via email using SMTP

---

## 📁 Project Structure

```
app/
│
├── main.py                # FastAPI entry point
├── agent.py              # Core AI agent logic
│
├── tools/
│   ├── pdf_tool.py       # PDF retrieval (RAG)
│   ├── sheets_tool.py    # Excel data processing
│   ├── api_tool.py       # External API integration
│
├── services/
│   ├── vector_store.py   # Embeddings + FAISS
│   ├── exporter.py       # PDF + Email automation
│
├── workflows/
│   └── report_generator.py  # Multi-step orchestration
│
└── ui.py                 # Streamlit interface
```

---

## 🧪 Example Use Cases

### 1. Knowledge Query

```
What is AI engineering roadmap?
```

### 2. Structured Data Query

```
Salary of ML engineer in Egypt
```

### 3. Real-time Data

```
AI jobs in Egypt
```

### 4. Multi-step Task

```
Generate report about AI engineer in Egypt
```

### 5. Automation

```
Generate report and send to email example@gmail.com
```

---

## 🛠️ Technologies Used

* Python
* LangChain
* FAISS
* HuggingFace Embeddings
* Groq API (LLM)
* Pandas
* Streamlit
* FastAPI
* RapidAPI (JSearch)
* SMTP (Email)
* ReportLab (PDF generation)

---

## 📊 Evaluation

The system satisfies all project requirements:

| Requirement         | Status |
| ------------------- | ------ |
| Data Retrieval      | ✅      |
| Data Processing     | ✅      |
| Multi-step Workflow | ✅      |
| Automation          | ✅      |
| Orchestration       | ✅      |
| UI                  | ✅      |
| Real API            | ✅      |

---

## 🎯 Conclusion

This project demonstrates a real-world AI agent system that:

* Makes intelligent decisions
* Uses multiple data sources
* Automates complex workflows

It goes beyond simple chatbots and represents a **production-style AI application**.

⭐ If you like this project, feel free to star the repo!
