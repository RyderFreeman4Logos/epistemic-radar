# Summary

本文介绍了基于LandingAI构建的LoanLens多智能体贷款审批与反欺诈系统。该系统利用ADE进行模式化文档字段提取，结合AOD进行护照视觉防伪检测，实现跨文档信息比对与一致性校验。系统通过可解释的评分模型与案例级RAG助手，将繁杂的借款人文件转化为结构化、可追溯的证据链，显著提升人工审核效率与决策透明度。核心价值在于将AI从演示工具转化为可信赖的业务工作流引擎。

Source: https://x.com/landingai/status/2071188066535162253?s=12


---

# @LandingAI
**LandingAI**

## Building a Multi-agent AI System for Intelligent Loan Processing and Fraud Detection

Manual loan review breaks down on the same expensive, repetitive work: pulling names, income, balances, addresses, and identity details out of a stack of borrower documents, then checking whether those facts agree with each other.

LoanLens was built to test a practical question: can AI handle the first pass of underwriting review in a way that is actually useful to operators, not just impressive in a demo?

The system ingests six borrower documents (bank statements, credit reports, pay stubs, tax returns, identity documents, utility bills), uses LandingAI ADE to extract structured fields, uses LandingAI AOD to inspect passport layout, computes KPIs, flags inconsistencies, produces an approval or manual-review recommendation, and then creates a case-scoped RAG assistant for follow-up questions.

The real value here is turning messy borrower files into structured, traceable evidence that feeds fraud checks, scoring logic, summaries, and reviewer workflows.

Why ADE over basic OCR

A generic model that could vaguely describe a PDF was not the goal. The team needed something better suited to operations: schema-driven extraction, traceability back to the source, and visual inspection where layout matters.

ADE let the team approach extraction as a schema problem instead of a template problem. For each borrower document, they defined the fields that mattered with Pydantic models and used those models to guide extraction. AOD gave the system a second signal beyond text. In the passport flow, AOD detected specific visual components and supported a tampering heuristic based on document geometry.

What made this useful wasn't that the model could read the document. It was that the system produced outputs downstream underwriting logic could trust, inspect, and reason over.

How the workflow runs

From the reviewer's point of view: upload the six-document package, extract with ADE, compute KPIs, run fraud checks, score the case as approved, manual_review, or rejected, and open a case-scoped RAG assistant for follow-up questions.

Uploaded files are stored under backend/resources/<case_id>/<document_type>/. The system persists outputs to the filesystem rather than a database, a tradeoff that keeps it easy to run, inspect, and debug locally.

 

Schema-driven extraction

Each document type has its own Pydantic schema. Bank statements focus on account identity and transaction structure. Credit reports focus on score, delinquencies, and liabilities. Pay stubs focus on payroll and recency. Tax returns focus on income normalization.

ADE returns three forms of output: structured JSON for KPI logic and scoring, markdown for summaries and header-aware retrieval, and parsed text for fallback search and chunking. In underwriting, a field is more valuable when the reviewer can see where it came from and how it moved through the pipeline.

 

Fraud checks beyond OCR

Once documents are structured, two fraud layers run.

The first is a cross-document name consistency check. The fraud engine collects borrower-name fields from all six document types, vectorizes them with TF-IDF, and flags mismatches when cosine similarity falls below 0.95. It is simple, but it surfaces mixed identities across otherwise plausible-looking files.

The second is a passport tampering check built on AOD. The system asks AOD to find three visual components on the passport: the MRZ, the photo, and the eagle. It keeps the largest detected box for each, then compares the normalized distances between them against stored reference geometry. The check isn't asking whether the document looks vaguely passport-like. It's asking whether these core components sit where they should on a normal document.

That second layer is where AOD made the system feel materially different.

 

Scoring a reviewer can inspect

The scoring model is intentionally simple: credit 23%, debt-to-income 23%, income recency 20%, delinquency risk 18%, liquidity 9%, plus smaller weights for income consistency, employment stability, and residency stability.

Thresholds: 60+ approved, 40 to 59 manual review, below 40 rejected. Fraud overrides sit above the score. A serious image-fraud signal can reject a case immediately, while text-based inconsistencies push the file into manual review.

The logic isn't hidden behind a single magic classification score. A reviewer can inspect which signals contributed to the decision and why.

 

Case-scoped RAG

After processing, reviewers still need to ask follow-up questions.

LoanLens creates a separate FAISS index per case, chunks content into 800-character segments with 160-character overlap, embeds with all-MiniLM-L6-v2, and answers through Amazon Nova Pro with a 12,000-character context budget. Retrieval stays scoped to the current borrower file.

That constraint matters. A reviewer should not get a plausible answer pulled from another case or from general model knowledge. If the current case does not support the answer, the assistant returns a grounded no-answer response tied to the provided documents.

What the build proved

Manual review pain is mostly reconciliation pain. The hard part is rarely one field on one file. It is stitching borrower facts together across six documents and noticing when they stop agreeing.

Traceability matters almost as much as extraction quality. ADE's structured outputs made the rest of the workflow more credible.

The strongest value of LandingAI here is operational, not cosmetic. AI being in the pipeline isn't the win. The win is that inconsistent, multi-format documents become signals that downstream business logic can actually use.

Full write-up: landing.ai/developers/how-we-built-loanlens-ai-with-landingai

Source code: github.com/rrahul1011/loanlens_ai

Demo video: youtube.com/watch?v=iKqOY-Nobv8
