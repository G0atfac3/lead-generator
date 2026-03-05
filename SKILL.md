# Lead Generator

Automated B2B lead generation. Finds potential customers, enriches data, exports lists.

## What It Does

- Scrapes leads from sources
- Enriches with email, phone, company data
- Filters by criteria
- Exports to CSV/Notion

## Setup

```bash
export OPENAI_API_KEY="your_key"
export HUNTER_API_KEY="your_hunter_key"  # optional
```

## Usage

```bash
python lead_gen.py --niche "SaaS" --count 100
```
