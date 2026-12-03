# Planned Feature: AI Insight Assistant

- **Status:** Planned (product spec, not built yet)
- **Project:** Financial Market & Company Performance Analyzer
- **Author:** Rajeev Eaga · December 2026

## Problem

Today the analyzer answers 6 fixed questions (`queries.sql`). To ask anything new, like "How did Meta's margin change after 2022?", a user has to write a new SQL query or edit the Python script. Someone who doesn't know SQL can't explore the data at all.

## Epic

**As a user who doesn't write SQL, I want to ask questions about the 5 companies in plain English and get an answer with a chart, so that I can explore the data without editing code.**

### Data flow

```
User question (plain English)
      │
      ▼
Claude API (LLM) ──► generates a SQL query against the `financials` table
      │
      ▼
Query runs on the 2020–2024 dataset (company, year, revenue, net_income, profit_margin)
      │
      ▼
Pandas returns the result ──► Matplotlib draws a chart
      │
      ▼
Claude API writes a 2–3 sentence summary of the result
```

---

## User Story 1: Ask a question in plain English

**As a** student comparing companies,
**I want to** type a question like "Which company grew revenue the fastest from 2020 to 2024?",
**so that** I get an answer without writing SQL.

**Acceptance criteria**
- The question is sent to the Claude API with the `financials` table schema, and the API returns one SQL `SELECT` query.
- Only `SELECT` queries run. Anything else (`DELETE`, `UPDATE`, `DROP`) is blocked.
- The generated SQL is shown next to the answer, so the user can check it.
- If the question asks about a company or year that isn't in the data, the assistant says so instead of guessing.

**Priority:** Must have

---

## User Story 2: See the answer as a chart

**As a** user reading the results,
**I want** each answer to come with a chart that fits the question,
**so that** I can see the trend at a glance.

**Acceptance criteria**
- Questions about change over time get a line chart (year on the x-axis), like the existing `revenue_chart.png`.
- Questions that compare companies get a bar chart, like the existing `profit_margin_chart.png`.
- Charts label units: revenue and net income in millions USD, profit margin in %.
- The chart can be saved as a PNG.

**Priority:** Must have

---

## User Story 3: Get a plain-language summary I can trust

**As a** user who isn't a finance expert,
**I want** a short written explanation of the result,
**so that** I understand what the numbers mean.

**Acceptance criteria**
- The summary is 2–3 sentences and uses only numbers from the query result.
- Every number in the summary matches the table shown. If the model returns a number that isn't in the result, the summary is not shown and the user sees the table only.
- The summary notes data limits when relevant (for example, Amazon's negative 2022 net income, or that the data covers only 2020–2024).

**Priority:** Should have

---

## Out of scope (for now)

- Live stock prices or real-time data
- Companies beyond the current 5
- Investment advice or predictions

## Open questions

- Should the data move from the hard-coded Python dataset to a SQLite file, so generated SQL can run on it directly?
- Which Claude model is cheapest while still producing correct SQL for this small schema?
- How should I test it? Idea: run the 6 existing questions in `queries.sql` through the assistant and check that it returns the same results.
