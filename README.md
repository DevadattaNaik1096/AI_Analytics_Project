# Problem Statement: AI-Driven Universal Data Analytics Engine
## 1. Project Overview
The goal of this project is to build a high-performance, CLI-based Python application that leverages **LangChain 1.0+** and Large Language Models
(LLMs) to perform automated Exploratory Data Analysis (EDA) and bespoke analytics. The system must be "data-agnostic," capable of ingesting
`CSV`, `XLSX`, or `JSON` formats and transforming raw data into structured insights based on natural language instructions.
Efficiency and modern standards are paramount; the project will utilize **Astral UV** for lightning-fast dependency management and reproducible
environments.
---
## 2. Project Scope
The application will serve as an intelligent bridge between raw datasets and actionable business intelligence. It must support:
* **Multi-format Ingestion:** Seamless handling of tabular and hierarchical data.
* **Natural Language Processing:** Translation of "spoken English" analytics requirements into executable code or data queries.
* **Automated EDA:** Default generation of statistical summaries, missing value reports, and distribution analyses.
* **Extensible Reporting:** Exporting findings into structured formats (PDF/Markdown) and visual summaries.
---
## 3. Technical Requirements & Stack
* **Language:** Python 3.12+
* **Environment Management:** [Astral UV](https://github.com/astral-sh/uv)
* **Orchestration:** LangChain 1.0+ (utilizing LCEL - LangChain Expression Language)
* **Data Handling:** Pandas, OpenPyXL, Polars (optional for performance)
* **LLM Integration:** OpenAI API (GPT-4o or O1 models)
* **UI/Layout:** Rich (for console visuals) or Streamlit (for Level 2)
---
## 4. Functional Levels of Evolution
### Level 0: Basic Automated Summarization
* **Input:** User provides a local file path via console input.
* **Process:** System identifies schema, identifies data types, and calculates basic statistics (Mean, Median, Mode, Skewness, Null counts).
* **AI Role:** Summarize the "story" of the data (e.g., "This dataset tracks retail sales across 5 regions with a notable dip in Q3").
* **Output:** A summary report printed to the console.
### Level 1: Conversational Custom Analytics
* **Input:** File path + Natural Language Prompt (e.g., "Find the correlation between marketing spend and user retention, then predict next month's
churn").
* **Process:** LangChain agents parse the prompt, generate the necessary Python code/logic, and execute it against the loaded dataframe.
* **AI Role:** Dynamic code generation and reasoning over specific analytical goals.
* **Output:** Specific answers to the user's questions and generated `.png` plots or `.csv` subsets.
### Level 2: Intelligent Dashboard & Advanced Reporting
* **Input:** Batch upload or single file with a "Design Format" instruction.
* **Process:** The system generates a comprehensive suite of reports. It builds a dashboard-style layout (using `Rich` for CLI tables/panels or a
lightweight web view).
* **AI Role:** Determining the *best* way to visualize specific data (e.g., "Since this is time-series data, I will generate a rolling average trend line").
* **Output:** A structured directory containing an `index.md` report, a folder of visualizations, and the processed "Cleaned" data.
---
## 5. Implementation Guidelines for Engineers
### I. Project Initialization (UV)
Do not use `pip` or `venv` directly. Initialize the project using:
~~~bash
uv init data-ai-appuv add langchain langchain-openai pandas openpyxl matplotlib seaborn rich
~~~
### II. Data Ingestion Layer
Create a `DataLoader` factory class that detects file extensions and returns a unified DataFrame object. Ensure it handles encoding issues and JSON
flattening.
### III. The LangChain 1.0+ Architecture
Utilize the latest `langchain-openai` integration.
* **Chain Design:** Use `create_pandas_dataframe_agent` or a custom LCEL chain that passes the dataframe schema (not the whole data) to the
LLM to minimize token costs.
* **Prompt Engineering:** Maintain a system prompt that defines the AI as a "Senior Data Scientist."
### IV. Implementation Logic (Strong Typing/Safety)
Following robust development practices, use Python type hinting extensively to ensure code quality:
~~~python
from typing import Protocol
import pandas as pd
class DataProcessor(Protocol):
def analyze(self, df: pd.DataFrame) -> str: ...
class AIAnalyticsEngine:
def __init__(self, api_key: str, model_name: str = "gpt-4o"):
self.model_name = model_name
# Implementation of LangChain 1.0+ LCEL logic here
def generate_eda(self, data: pd.DataFrame) -> dict:
"""
Analyzes data without mutating original state.
"""
summary = {
"shape": data.shape,
"types": data.dtypes.to_dict(),
"stats": data.describe().to_dict()
}
return summary
~~~
### V. Error Handling
* Handle `API Quota` limits gracefully.
* Validate data integrity before passing schemas to the LLM.
* Sanitize LLM-generated Python code before execution (use `exec` with caution or a sandboxed environment).
---
## 6. Success Metrics
1. **Versatility:** Ability to process a 50MB CSV and a nested JSON with the same command.
2. **Accuracy:** Natural language prompts should result in correct Pandas operations 90% of the time.
3. **Speed:** Analysis generation (excluding LLM latency) should be near-instantaneous due to UV-optimized environment and efficient code.
4.