"""Write the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR override)."""
import os

ENTRY = """The self-refreshing overdue list (Excel 365, paste in F2 — it spills)
Columns: A Customer, B Amount, C Due, D Status.
=IFERROR(SORT(FILTER(HSTACK(A2:B1000,TODAY()-C2:C1000),(C2:C1000<>"")*(C2:C1000<TODAY())*(D2:D1000<>"Paid")),3,-1),"✓ nothing overdue")

Example (today = 15 Dec 2026):
Customer | Amount | Due    | Status
Ana      | 400    | 1 Dec  | Open
Ben      | 250    | 10 Dec | Open
Cy       | 900    | 20 Nov | Paid
Dee      | 300    | 20 Dec | Open
Result F2:H3 (customer, amount, days overdue):
Ana | 400 | 14
Ben | 250 | 5

When to use: every collections run — no filtering, sorting or helper column over 999 rows; tomorrow it re-sorts itself.

Error checklist:
• #SPILL! — clear F2:H1000 so the answer can spill.
• A due date ignored — it is text, not a date. Test =ISNUMBER(C2); retype it.
• A paid invoice still listed — status must read exactly Paid; TRIM column D to kill trailing spaces.
• Wrong rows — all ranges must share rows 2–1000; extend the 1000 everywhere together."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
