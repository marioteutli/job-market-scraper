# Job Market Scraper & Skills Analyzer

A Python data pipeline that collects and analyzes tech job postings across British Columbia to identify the most in-demand programming languages, frameworks, and tools for Computer Science internships and entry-level roles.

## Features
- **Automated Scraping:** Collects job listings from recruiting platforms (e.g., Indeed, LinkedIn) using `python-jobspy` and `pandas`.
- **Data Cleaning & Deduplication:** Standardizes job metadata and removes duplicate postings.
- **Regex Skill Extraction:** Uses word-boundary regular expressions to accurately count technical keywords without false positives (e.g., matching `Go` without flagging `Google`).
- **Role Segmentation:** Categorizes skill demand across Software Engineering, Data/AI, and Cybersecurity roles.

## Tech Stack
- **Language:** Python
- **Libraries:** `pandas`, `python-jobspy`, `re` (Regex)

## Usage
1. Clone the repository:
   ```
   git clone [https://github.com/marioteutli/job-market-scraper.git](https://github.com/marioteutli/job-market-scraper.git)
   cd job-market-scraper

 
Install dependencies: 
 ```
  pip install pandas python-jobspy
   ```
   
  Run the scraper and analyzer:
   ```
  python scraper.py
   ```
