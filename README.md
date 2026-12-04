# BankIntel | U.S. bank intelligence

BankIntel helps bank teams compare institutions and helps software providers bring those comparisons into their own products. It organizes public FDIC and FFIEC reporting around questions about a bank’s funding, liquidity and peers.

[Explore BankIntel](https://getbankintel.com) · [API guide](https://getbankintel.com/docs/) · [Agent guide](https://getbankintel.com/agents/)

## One question, two workflows

A treasury analyst preparing for a committee meeting wants to explain a change in the loan-to-deposit ratio. The web app lets the analyst review an institution’s balance sheet, historical trends and peer comparisons.

A banking software team wants its users to ask a similar question inside an existing platform. The API provides structured financial measures that the platform can present alongside the institution and reporting date. Autonomous software can also access supported endpoints through x402.

## Try the funding example

Run these commands from the repository root with Python 3. The example runs offline using the standard library.

```sh
python3 funding.py
python3 -m unittest -v
```

| Illustrative quarter end | Net loans | Deposits | Net loans / deposits |
| --- | ---: | ---: | ---: |
| June 30 | $800 million | $1 billion | 80.00% |
| September 30 | $840 million | $1.1 billion | 76.36% |

Loans grew by $40 million, yet the ratio fell by 3.64 percentage points because deposits grew faster. The example converts balances from thousands of dollars to dollars, preserves missing values and rounds the change only for display.

## Reporting cadence

Call Reports describe a bank at a quarterly reporting date. FDIC Summary of Deposits provides an annual view of branch deposits. When comparing institutions, use a common reporting period and retain the source with the result.

BankIntel is a product of Helix Foundry LLC in Shelton, Connecticut. Contact [hello@getbankintel.com](mailto:hello@getbankintel.com).
