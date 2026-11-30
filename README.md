# BuildingWorld - Search Keyword ETL Validation

## Problem
BuildingWorld.ai is India's AI-powered visual commerce platform for homes (77,500+ products, 4,200+ brands). Search must only return results for products that actually exist.

## What I Built
Python ETL validator that compares `search_keywords.csv` vs `products.csv` and flags data quality bugs.

## Bugs Found
- `teak wood door` exists in catalog but shows 0 results
- `2bhk apartment chennai` does NOT exist but shows 15 results

## How to Run
python tests/validate_keywords.py
python -m pytest tests/test_validate.py -v

## Tech
Python, Pytest, CSV, ETL, Data Validation