# Intelligent Document Processing & RAG

**Research-stage document intelligence · OCR preparation · Traceable information ingestion**

[Portfolio](README.md) · [Evidence policy](evidence-and-access.md)

## 1. Engineering problem

Organizational PDFs can contain healthy or damaged text layers, scanned content, tables and mixed layouts. Treating every page identically may lose spatial context, process unnecessary content or return corrupted text. Retrieval systems benefit from structured, traceable ingestion.

## 2. Intended workflow and decisions

The restricted project researches document profiling, region-level routing, layout analysis, extraction preparation and preservation of page/region metadata. Its local visual inspection workflow and structured manifests allow review of routing decisions.

| Decision area | Why it matters |
|---|---|
| Profile before extraction | Different document conditions require different processing |
| Preserve spatial evidence | Keep page and region references for downstream traceability |
| Separate routing from extraction | Evaluate each stage independently |
| Explicit uncertainty | Avoid silently treating unconfirmed content as valid extraction |

## 3. Evidence and research scope

The CPU replay on the maintained router generated two annotated pages. It routed the caption to native text extraction and the bordered table to table extraction. A second page with a hidden text layer routed to OCR. The deliberately corrupt third PDF appeared as a failed document in a partial batch.

![Actual synthetic router overlay showing separate caption and table regions](evidence/router-table-overlay.png)

| Verification on `55f7be2` | Result |
| --- | --- |
| Base, semantic and general software tests | 88 + 14 + 8 passed |
| Mocked integration | 4 checks passed |

The capture comes from the structural CPU backend on an existing generated fixture. It illustrates routing and traceability. The software checks do not measure OCR accuracy or validate retrieval.

The public [Quality Operations Hub](../public-projects/quality-operations-hub/README.md) illustrates the transferable information-system principles of validated records, provenance, uncertainty-aware advice and human-reviewed workflows. It is not the document router and does not perform OCR or RAG.

## 4. Qualification and organizational value

A potential use is preparing heterogeneous records for searchable knowledge systems. Evaluation must distinguish region detection, table structure, extraction fidelity and retrieval outcomes. Independent rights-cleared document families, human annotations, source-group separation, uncertainty analysis and latency measurements are required. No deployed end-to-end enterprise RAG service is claimed.

## 5. Provenance and access

The [PDF Router 7.4.0 structural release](https://github.com/mahdi-gholampour/Enterprise-Document-Review/releases/tag/router-structural-v7.4.0) is a public CPU research snapshot with structural routing and page-region geometry. The original source documents, model assets and unpublished components remain restricted. This case study includes a permitted synthetic overlay and software-verification results.

[Enterprise Document Review](https://github.com/mahdi-gholampour/Enterprise-Document-Review) is a separate AI-assisted application. Its fictional certificate workflow uses human field confirmation and quality approval for a versioned JSON handoff. The structural release notes and the application's acceptance records describe the interoperability evidence and its limits.
