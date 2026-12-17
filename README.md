# Enterprise AI-Powered IT Support Ticket Intelligence & Resolution Platform

> **Internship Project | The IoT Academy × upSkiLL Campus | Six-Week Program**

An end-to-end applied AI platform designed to assist IT support teams with ticket understanding, classification, prioritization, routing, resolution-time estimation, semantic retrieval of historical tickets, and grounded response suggestions using Retrieval-Augmented Generation (RAG).

**Project status:** In progress — initial repository scaffold  
**Implementation note:** Dataset, target labels, approved LLM provider, deployment requirements, and final feature scope must be confirmed with the assigned internship mentor before implementation.

## Project objectives

1. Analyse and audit an approved IT support ticket dataset.
2. Build and evaluate NLP/ML baselines for ticket category, priority, and department prediction.
3. Explore transformer-based representations and compare them with classical ML baselines.
4. Estimate ticket resolution time when reliable creation and resolution timestamps are available.
5. Retrieve similar historical tickets using semantic search.
6. Generate evidence-grounded response suggestions using RAG and an approved LLM.
7. Integrate the components behind an API and provide a demonstrable user interface.
8. Test, document, and package the application for the final internship demonstration.

## High-level architecture

```text
                ┌──────────────────────────────┐
                │       User / Support Agent   │
                └──────────────┬───────────────┘
                               │
                ┌──────────────▼───────────────┐
                │      Web UI (Streamlit*)     │
                └──────────────┬───────────────┘
                               │ HTTP
                ┌──────────────▼───────────────┐
                │       FastAPI Application    │
                │ validation • orchestration   │
                └──────────────┬───────────────┘
                               │
       ┌───────────────────────┼────────────────────────┐
       │                       │                        │
┌──────▼────────┐     ┌────────▼────────┐      ┌────────▼────────┐
│ Classification│     │ Resolution-time │      │ Semantic Search │
│ category      │     │ regression      │      │ embeddings      │
│ priority      │     │ (if data allows)│      │ vector index    │
│ department    │     └─────────────────┘      └────────┬────────┘
└───────────────┘                                        │
                                                ┌───────▼────────┐
                                                │ RAG Orchestrator│
                                                │ retriever + LLM │
                                                └───────┬────────┘
                                                        │
                                                ┌───────▼────────┐
                                                │ Suggested reply│
                                                │ + source tickets│
                                                └────────────────┘

       Shared foundations: approved data • preprocessing • evaluation
       • privacy controls • logging • tests • documentation
```

`*` Streamlit is a proposed rapid UI option, not a confirmed academy requirement. Confirm frontend and deployment expectations with the mentor.

## Repository structure

```text
enterprise-ai-it-support-ticket-intelligence/
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
├── requirements.txt
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── configs/
│   ├── README.md
│   └── model_config.yaml
├── data/
│   ├── README.md
│   ├── raw/.gitkeep
│   ├── interim/.gitkeep
│   ├── processed/.gitkeep
│   └── external/.gitkeep
├── notebooks/
│   ├── 01_data_audit_and_eda.ipynb
│   ├── 02_text_preprocessing.ipynb
│   ├── 03_classification_baselines.ipynb
│   ├── 04_transformer_experiments.ipynb
│   ├── 05_resolution_time_regression.ipynb
│   ├── 06_semantic_search_experiments.ipynb
│   └── 07_rag_evaluation.ipynb
├── sql/
│   └── README.md
├── src/
│   └── ticket_intelligence/
│       ├── __init__.py
│       ├── config.py
│       ├── data/
│       │   ├── __init__.py
│       │   ├── load.py
│       │   ├── validate.py
│       │   └── split.py
│       ├── preprocessing/
│       │   ├── __init__.py
│       │   └── text.py
│       ├── classification/
│       │   ├── __init__.py
│       │   ├── train.py
│       │   └── predict.py
│       ├── regression/
│       │   ├── __init__.py
│       │   ├── train.py
│       │   └── predict.py
│       ├── retrieval/
│       │   ├── __init__.py
│       │   ├── embeddings.py
│       │   ├── index.py
│       │   └── search.py
│       ├── rag/
│       │   ├── __init__.py
│       │   ├── prompts.py
│       │   ├── generator.py
│       │   └── pipeline.py
│       ├── evaluation/
│       │   ├── __init__.py
│       │   ├── classification.py
│       │   ├── regression.py
│       │   ├── retrieval.py
│       │   └── rag.py
│       └── safety/
│           ├── __init__.py
│           └── pii.py
├── api/
│   ├── __init__.py
│   └── main.py
├── app/
│   └── streamlit_app.py
├── tests/
│   ├── conftest.py
│   ├── test_preprocessing.py
│   ├── test_api.py
│   └── test_data_validation.py
├── artifacts/
│   ├── models/.gitkeep
│   └── vector_index/.gitkeep
├── reports/
│   ├── figures/.gitkeep
│   ├── metrics/.gitkeep
│   └── weekly/.gitkeep
├── docs/
│   ├── project_charter.md
│   ├── requirements_and_assumptions.md
│   ├── data_dictionary_template.md
│   ├── data_privacy.md
│   ├── system_architecture.md
│   ├── evaluation_plan.md
│   ├── api_contract.md
│   ├── testing_plan.md
│   └── final_demo_checklist.md
└── scripts/
    ├── run_api.py
    └── run_ui.py
```

## Model and component plan

| Capability | Candidate approach | Output |
|---|---|---|
| Ticket category | TF-IDF + Logistic Regression / Linear SVM baseline; compare alternatives | Category label |
| Priority | Text classification baseline; compare alternatives | Priority label |
| Department routing | Text classification baseline; compare alternatives | Queue/team label |
| Resolution time | Regression model using only features available at ticket creation | Estimated duration |
| Similar-ticket retrieval | Sentence Transformer embeddings + FAISS or Chroma | Ranked historical tickets |
| Suggested response | RAG retriever + mentor-approved hosted or open-source LLM | Draft response with source ticket references |

These are capabilities, not a commitment to six separately trained models. The three classification tasks may use separate estimators or a shared/multi-output design if justified by the dataset. Final choices must be based on experiments and evaluation.

## Suggested six-week workstreams

| Week | Workstream | Main evidence/deliverables |
|---|---|---|
| 1 | Problem framing, data audit, EDA, SQL | Data dictionary, EDA notebook, data-quality report |
| 2 | Text preprocessing and classical ML baselines | Reproducible classification experiments and metrics |
| 3 | Transformer experiments and resolution-time regression | Model comparison and regression evaluation |
| 4 | Embeddings and semantic retrieval | Vector index, retrieval evaluation |
| 5 | RAG and response evaluation | RAG pipeline, groundedness/error analysis |
| 6 | Integration, API, Docker, documentation and demo | Tested application, repository, report and presentation |

Follow the academy's actual platform tasks, mentor instructions, and deadlines if they differ from this planning structure.

## Quick start

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn api.main:app --reload
```

Run the proposed Streamlit UI:

```bash
streamlit run app/streamlit_app.py
```

Run tests:

```bash
pytest
```

## Data, privacy, and security

- Do not commit raw, confidential, personally identifiable, or mentor-provided ticket data.
- Keep data files local and use approved access-controlled storage.
- Commit only synthetic/sample data that is safe to share and explicitly permitted.
- Never commit API keys, passwords, access tokens, or `.env` files.
- Redact or exclude PII before sending text to an external LLM API.
- Confirm dataset licence, data-sharing rules, approved LLM provider, and hosting requirements with the mentor.
- Treat generated responses as suggestions requiring human review, not autonomous resolutions.

## Evaluation principles

- Classification: macro-F1, per-class precision/recall, confusion matrix.
- Regression: MAE and median absolute error; inspect target distribution and leakage.
- Retrieval: Recall@K, MRR and nDCG on a labelled query set.
- RAG: correctness, groundedness, completeness, relevance, citation/source support, and safe fallback behaviour.
- System: API tests, latency, failure handling, input validation and reproducibility.

## Current status

This repository is an organised project scaffold. No dataset, trained model, benchmark result, or deployment is claimed yet. Populate the implementation as each internship task is completed and record actual results in `reports/`.

## Acknowledgement

Prepared as the working repository for the six-week hands-on project and training internship program by The IoT Academy, powered by upSkiLL Campus. Follow official program instructions for attribution and permitted use of program materials.
