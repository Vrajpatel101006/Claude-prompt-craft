# Example 10 — Work from attached files

## Rough request

`Summarize the attached reports and compare the recommendations.`

## Refined prompt

~~~text
Read the files actually attached to this conversation. Identify each file by its supplied filename and inspect the relevant pages, tables, and figures before summarizing.

Prepare:
1. A concise summary of each report's purpose and main findings.
2. A side-by-side comparison of the recommendations.
3. Areas where the reports agree, disagree, or use different assumptions.
4. Evidence references using page numbers or section headings where available.
5. A short conclusion that distinguishes the reports' stated facts from your interpretation.

Do not invent missing pages, filenames, figures, or conclusions. If a file is unreadable, incomplete, or appears to be a scan that needs visual inspection, state that limitation rather than guessing. Keep the comparison grounded in the provided files; do not introduce outside sources unless I ask.
~~~

## Why it is better

It points to the real attachments, requires evidence references, and gives Claude a safe way to handle unreadable or incomplete source material.
