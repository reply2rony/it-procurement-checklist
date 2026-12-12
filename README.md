# IT Procurement Checklist

A starter checklist for buying IT equipment and software — a laptop,
a printer, a switch, a software licence, or a service contract.
Every purchase is written down before money is spent, so the team
knows what is needed, what it costs, who approved it, and what was
actually delivered. A purchase with no record is the purchase nobody
can explain when the warranty claim comes.

> **Sample / Demo only.** Every item, vendor, person, date, and
> price in this repo is placeholder example content. It is a learning
> template, not a real purchase record. Adapt it with your own
> approval process, and never put real staff names, contact details,
> or internal system names in it.

## What's inside

| File | What it is |
| --- | --- |
| `it-procurement-checklist.csv` | Procurement checklist log template (sample rows) |
| `docs/procurement-guide.md` | How to run an IT purchase, step by step |
| `docs/diagram.png` | Sample procurement flow diagram (demo) |
| `scripts/procurement-summary.py` | Starter script: summarise the procurement log |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `it-procurement-checklist.csv` and replace the sample rows
   with your own purchases. Keep the sample rows as a format
   reference or delete them.
2. Read `docs/procurement-guide.md` and work through the five
   parts: need, compare, approve, order, and receive.
3. Run the summary script to see the state of your procurement log
   at a glance:

   ```bash
   python3 scripts/procurement-summary.py it-procurement-checklist.csv
   python3 scripts/procurement-summary.py it-procurement-checklist.csv --as-of 2026-12-12
   ```

4. No order goes ahead without an approval recorded in the log. If
   it is not in the log, it did not happen — and if money was spent
   without a log entry, that is a problem to report, not a purchase
   to hide.

## The five parts (in brief)

1. **Need** — write down what is needed, why, and who needs it. A
   purchase with no reason is a purchase that should not happen.
2. **Compare** — get more than one quote when the amount matters.
   Compare price, warranty, delivery time, and after-sales support
   — the cheapest price is not always the cheapest purchase.
3. **Approve** — a named approver signs off before the order is
   placed. The person who wants the item is not the person who
   approves the spend.
4. **Order** — place the order with the chosen vendor, record the
   order details, and keep the invoice and warranty papers.
5. **Receive** — check the delivery against the order, test the
   item, record it in the asset register, and close the purchase.

## License

MIT — see `LICENSE`.
