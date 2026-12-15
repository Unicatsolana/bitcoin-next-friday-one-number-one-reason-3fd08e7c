# Test results

Command: `python3 main.py /tmp/btc-friday-out`

Output `/tmp/btc-friday-out/entry.txt` (exact, one line + trailing newline):

```
BTC $42,850 on Friday, Dec 18: today's break under $45,055 leaves thin bids, so forced sellers keep chasing price lower into the weekend.
```

- Char count: 137 (limit 1–160) — PASS
- Single line, no embedded newline — PASS
- Exact BTC figure, not a range — PASS
- Dated (Friday, Dec 18) with one concrete reason — PASS
- main.py asserts length/no-newline/non-empty before writing — PASS
