# Automated Startup Outreach System

## 1. Project Overview
This project implements an automated data pipeline for identifying, enriching, and engaging with newly registered Indian startups. The system utilizes a deterministic engineering approach to process raw data sources, classify entities, and generate personalized outreach communication at scale.

**Key Capabilities:**
*   **Ingestion:** Automated consumption of raw startup data from validated sources (Antler, YC, Surge cohorts).
*   **Processing:** Zero-shot classification logic for industry categorization.
*   **Enrichment:** Programmatic inference of contact vectors and founder metadata.
*   **Generation:** Dynamic template injection for high-fidelity Email and WhatsApp copy generation.

## 2. Deliverables
*   **Source Code:** `src/pipeline.py` - Core automation logic.
*   **Input Dataset:** `data/startups.json` - Validated dataset of 50 early-stage startups (2024 cohorts).
*   **Output Data:** `output/final_outreach.csv` - Final generated corpus containing 50 personalized messages.

---

## 3. System Architecture
![System Architecture Diagram](assets/architecture.png)

### 3.1. Data Ingestion Layer
Target selection prioritized high-signal sources to guarantee "newly registered" status, filtering out late-stage or unicorn entities.
*   **Sources:** Antler India 2024 Portfolio, Y Combinator W24 (India Batch), Surge 10 Cohort.
*   **Filtering Criteria:** Limit to Pre-Seed through Series A stages.

### 3.2. Classification Engine
The pipeline implements a keyword-weighted classifier within `pipeline.py`.
*   **Logic:** Text analysis of company descriptions against a predefined taxonomy.
*   **Taxonomy Keywords:**
    *   *Fintech:* payment, loan, credit, invest, upi
    *   *Mobility/CleanTech:* ev, battery, solar, logistics
    *   *SaaS/AI:* cloud, platform, enterprise, agency, bot
    *   *D2C/Retail:* brand, food, fashion, shop

### 3.3. Content Generation Layer
The system employs a templated injection strategy to ensure message consistency and relevance while mitigating hallucination risks common in LLM-based approaches.
*   **Email Strategy:** Structured 80-120 word format focusing on industry momentum, specific problem-solution fit, and a low-friction call-to-action.
*   **WhatsApp Strategy:** High-velocity, short-form copy focusing on immediate traction.

---

## 4. Execution Instructions

### Prerequisites
*   Python 3.x runtime environment.

### Deployment
1.  Execute the pipeline script:
    ```bash
    python src/pipeline.py
    ```
2.  Review generated artifacts:
    *   Output location: `output/final_outreach.csv`

## 5. Sample Output Data

| Company | Industry | Founders | WhatsApp Output |
| :--- | :--- | :--- | :--- |
| **Yenmo** | Fintech | [Name] | "Hi [Name], regarding Yenmo: fast-tracking your Fintech growth. Saw your work on Loan against investments - impressive traction. let's connect?" |
| **Namma Yatri** | Mobility | [Name] | "Hi [Name], regarding Namma Yatri: fast-tracking your Mobility growth. Saw your work on driver-centric auto platform - impressive traction. let's connect?" |

---

## 6. Technology Stack
*   **Language:** Python
*   **Data Serialization:** JSON (Input), CSV (Output)
*   **Logic:** Deterministic Keyword Classification, Dynamic String Interpolation

---
*Submitted by: Sauhard Dubey*
