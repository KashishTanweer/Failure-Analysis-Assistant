#  UAV Failure Analysis Assistant using RAG

An AI-powered Failure Analysis Assistant that leverages **Retrieval-Augmented Generation (RAG)** to analyze UAV incident reports, maintenance manuals, and technical documentation. The assistant retrieves similar historical incidents and provides probable causes, corrective actions, and preventive recommendations.

---

# Features

*  Ingests UAV manuals, maintenance guides, and incident reports
*  Semantic similarity search using vector embeddings
*  Retrieval-Augmented Generation (RAG) pipeline
*  Root cause analysis of UAV failures
*  Suggests corrective and preventive actions
*  Interactive Streamlit-based user interface
*  Fully open-source implementation

---

# Tech Stack

**Python, Streamlit, LangChain (LCEL), ChromaDB, Sentence Transformers (all-MiniLM-L6-v2), Hugging Face Transformers, Qwen2.5 / Phi-3 Mini, PyPDFLoader, Pandas**

---

# Project Architecture

```text
User Query
    │
    ▼
Retriever (ChromaDB)
    │
    ▼
Relevant Documents
    │
    ▼
Prompt Template
    │
    ▼
Open Source LLM
(Qwen2.5 / Phi-3 Mini)
    │
    ▼
Failure Analysis Report
    │
    ▼
Streamlit Interface
```

---

# Dataset

The knowledge base consists of:

### Technical Documents

* LiPo Battery Guides
* UAV Communication Manuals
* Pixhawk User Guides
* GNSS Failure Analysis Documents
* IMU Calibration Manuals
* GPS Troubleshooting Documents

### Incident Reports

Synthetic incident datasets were generated for:

* Battery Failures
* Communication Failures
* Navigation Failures
* Flight Controller Failures

---

# Folder Structure

```text
Failure Analysis Assistant/

├── data/
│   ├── battery/
│   ├── communication/
│   ├── flight_controller/
│   ├── navigation/
│   └── incident_reports/
│
├── scripts/
│   ├── 1.data_loader.py
│   ├── chunker.py
│   ├── 3.vector_db.py
│   ├── test_retriever.py
│   └── rag_chain.py
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/KashishTanweer/Failure-Analysis-Assistant

cd Failure-Analysis-Assistant
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```
---

# Building the Vector Database

Load documents
```bash
python scripts/1.data_loader.py
```
Create chunks

```bash
python scripts/2.chunker.py
```

Generate embeddings and vector database

```bash
python scripts/3.vector_db.py
```

---

# Running the Application

```bash
streamlit run app.py
```

---

# Example Queries

```text
Battery temperature reached 60C
Battery swollen after charging
GPS signal lost during autonomous mission
Telemetry link disconnected
IMU calibration failed
Flight duration reduced by 40%
```
---

# Sample Output

```text
Probable Cause:
High internal resistance

Similar Incidents:
BAT-013
BAT-016

Corrective Actions:
Inspect battery terminals

Preventive Actions:
Monitor discharge current
Balance battery every 5 cycles
```

---

# Future Improvements

* Hybrid Retrieval (BM25 + ChromaDB)
* Historical Memory Integration
* Incremental Knowledge Base Updates
* Advanced Analytics Dashboard
* FastAPI/Flask Backend Support
* Docker Deployment


# Screenshots


```text
screenshots/UI.png

screenshots/result.png
```
