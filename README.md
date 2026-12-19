[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Public HTML Crawl, SHA-256 Change Detection & Backoff API Pipeline

[![CI](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **Zero-bloat Python stdlib `HTMLParser` crawler that strips scripts/SVGs, prioritizes same-host product/service links, tracks page SHA-256 hashes in SQLite to skip unchanged pages, pushes updates with exponential backoff on `429`/`5xx`, and writes styled `.xlsx` sync ledgers.**

---

## Live Execution & Deliverable Preview

![Live Execution Demo](assets/demo.gif)

### Before → After Verified Deliverable

![Before and After Preview](assets/preview.png)

> **NDA Privacy Notice:** All sample client names, reference numbers, domains, and emails use `**` masking to protect client confidentiality. No source credentials or private endpoints are included.

---

## Who Needs This & Client Pain Points

| Typical Client | Manual Bottleneck | Automated Outcome |
| :--- | :--- | :--- |
| **B2B Directory & Catalog Teams** | Crawling entire supplier sites daily wastes bandwidth re-uploading unchanged pages | SQLite `content_hash` diffing skips identical content deterministically |
| **API Integration Developers** | Rate limits (`429`) or gateway blips (`503`) abort naive batch sync scripts mid-run | Built-in exponential backoff retries transient failures safely |
| **Deployment-Constrained Teams** | Heavy C-extension HTML parsers fail on restricted environments | Uses pure Python stdlib `HTMLParser` with automatic charset fallback |

---

## Features & Pipeline Architecture

```mermaid
flowchart LR
    A["Public Target Pages"] --> B["CleanHTMLParser + Same-Host Priority Links"]
    B --> C["SHA-256 Hash vs SQLite State"]
    C -- "Unchanged" --> D["Skip API Call"]
    C -- "Created / Updated" --> E["POST with Exponential Backoff (429/5xx)"]
    E & D --> F["Styled .xlsx + utf-8-sig Sync Ledger"]
```

- **Zero HTML Parser C-Deps:** Clean stdlib `HTMLParser` removes scripts, styles, SVGs, and inline boilerplate.
- **Same-Host Priority Routing:** Filters external ad/social links while prioritizing `/products`, `/services`, and `/about` routes.
- **Idempotent Hash Ledger:** SQLite tracks `CREATED`, `UPDATED`, and `UNCHANGED` per page slug.
- **Audit Deliverable:** Generates `crawl_sync_ledger.xlsx` and `crawl_sync_ledger.csv` per batch.

---

## Core Code Highlights

```python
row = conn.execute("SELECT content_hash FROM crawl_state WHERE slug = ?", (item["slug"],)).fetchone()
if row and row[0] == item["content_hash"]:
    return "UNCHANGED"
```

---

## Quick Start & Automated Tests

```bash
pip install -r requirements.txt
python crawler_pipeline.py --output-dir out
# Run unit test suite:
python -m unittest discover -s tests -v
```

---

## Want a Custom Automation Pipeline?

Send 1–2 representative sample files or requirements via [mrhusiling.github.io](https://mrhusiling.github.io#estimator) (or email `mr.husiling@gmail.com`) to get a **free 20-row sample preview** before ordering.
