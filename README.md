# Pulsegen – Review Trend Analysis (Senior AI Engineer Assignment)

## Problem Statement
Product teams receive thousands of app reviews daily. Manually tracking user issues, feature requests,
and feedback trends is not scalable. This project demonstrates an AI-driven pipeline to automatically
extract, consolidate, and analyze review topics over time.

## Approach
1. Reviews are collected with associated dates (daily batches).
2. Each review is converted into a short topic label (issue/request/feedback).
3. Semantically similar topics are merged into a single canonical topic.
4. Topics are counted per day.
5. A trend table is generated showing topic frequency over time.

## Current Implementation
- Rule-based topic extraction is used for demonstration.
- Topic consolidation logic ensures similar complaints are grouped together.
- Final output is a CSV table with:
  - Rows = Topics
  - Columns = Dates
  - Cells = Frequency of occurrence

## Output
The final output (`output.csv`) shows how different issues trend day-by-day, enabling product teams
to quickly identify rising or declining user concerns.

## Scalability & AI Extension
In production:
- Rule-based topic extraction can be replaced with LLM-based agents.
- Topic deduplication can be enhanced using embeddings and semantic similarity.
- The same pipeline can scale to thousands of daily reviews.

## Tech Stack
- Python
- JSON for input
- CSV for output

## Notes
This project uses sample data for demonstration purposes. The architecture is designed to support
real-world Google Play Store review ingestion.
