# Example 8 — Analyze a dataset

## Rough request

`Analyze this Excel file and tell me what it means.`

## Refined prompt

~~~text
Analyze the supplied spreadsheet and explain the most important findings for a non-technical reader.

First inspect the sheets, column names, data types, units, date ranges, and missing or inconsistent values. State any cleaning assumptions before using them. Check formulas and totals where possible. Do not infer causation from correlation.

Identify meaningful trends, outliers, and comparisons that help answer the business question. Support numerical claims with the relevant calculations and clearly distinguish observations from interpretations. If the file does not contain enough information to answer a question, say so.

Return an executive summary, a concise findings table, and a short section on data-quality limitations. Include charts only where they make a pattern easier to understand.
~~~

## Why it is better

It defines data validation, analytical limits, evidence, and a reader-oriented output.
