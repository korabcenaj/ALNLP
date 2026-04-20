# Albanian NLP Corpus Collection

This project collects, cleans, deduplicates, and annotates Albanian text data for NLP tasks, including dialect-balanced NER and dialect classification.

## Features
- Download and filter Albanian text from Common Crawl/OSCAR
- Download and clean Albanian Wikipedia dumps
- Scrape news sites (Shqiptarja, Telegrafi)
- Deduplicate and normalize text
- Integrate with Label Studio for annotation

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run scripts in `src/` for each data source:
   - `filter_oscar_commoncrawl.py` — Extract Albanian from OSCAR/Common Crawl
   - `clean_wikipedia.py` — Clean Albanian Wikipedia dump
   - `scrape_news.py` — Scrape news articles
   - `deduplicate_normalize.py` — Deduplicate and normalize all sources
   - `label_studio_integration.py` — Upload to Label Studio for annotation
3. Use Label Studio for NER and dialect annotation

## Directory Structure
- `src/` — All scripts
- `data/` — Raw and processed data
- `notebooks/` — (Optional) Jupyter notebooks for exploration

## Usage
See each script in `src/` for details and arguments. Update file paths as needed for your environment.
