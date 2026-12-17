![LabelLint — your skincare claim checker](assets/labellint-banner.jpg)

# LabelLint

A Python class project that checks skincare marketing claims across four regions — the United States, Canada, the European Union, and the United Kingdom — and scores each claim **green**, **yellow**, or **red**, with rewrite suggestions for claims that need work.

> **Teaching demo, not regulatory advice.** LabelLint was built as a Python Methodologies final project to explore how claim language varies by region. It is not a substitute for review by a qualified regulatory professional.

## What it does

- Scores individual claims green / yellow / red for the US, Canada, EU, and UK
- Suggests rewrites for flagged claims
- Batch mode: evaluates large claim sets (12,000 claims in under one second in testing) and produces
  - an overall health score,
  - red flags broken down by region,
  - the top trigger phrases driving flags, and
  - a fix-it list

## Running it

No dependencies beyond the Python standard library.

```bash
# 1. Generate the sample claims data file (claims.txt)
python3 makeclaims.py

# 2. Score the claims
python3 labellint.py
```

`labellint.py` reads `claims.txt`, writes per-claim results to `labellint_results.txt`, a summary to `report_card.txt`, and then offers an interactive mode for checking individual claims. `claims.txt` and `labellint_results.txt` are generated files and are not tracked in this repo.

## Files

- `labellint.py` — main program (batch scoring + interactive claim checker)
- `labellintlib.py` — region rules, verdict logic, and data structures
- `makeclaims.py` — generates the sample `claims.txt` data file
- `report_card.txt`, `claim_grader.txt`, `claim_history.txt` — sample outputs

## Background

Built by Preethi Devarapalli as a Python Methodologies final project (Rutgers MBS in Drug Development and Discovery), drawing on an interest in regulatory affairs and AI-assisted claims review.
